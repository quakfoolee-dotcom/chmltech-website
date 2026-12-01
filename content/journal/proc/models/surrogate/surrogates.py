"""Surrogate models of the CFD dataset (Chmltech Online Journal, Vol. 106, Issue 25).

Inputs x = (blade angle, D/T, C/T) scaled to [0, 1] over the design ranges; outputs Np (impeller torque) and Nq.
  GP     Gaussian process, constant x anisotropic RBF + white noise, normalized targets, 10 optimizer restarts
  RS     full quadratic response surface (10 terms), least squares (ridge 1e-8 for the small-sample learning curve)
  NN     multilayer perceptron, 2 x 16 tanh units, L-BFGS, L2 1e-3, average of 5 networks with different seeds
  BASE   published values only: Np = 1.27 at 45 deg scaled with blade angle by the Hiraoka et al. (1997) pitched-paddle
         form (2 theta / pi)^0.9 sin^1.6 theta; Nq = 0.79 (Hemrajani and Tatterson 2004); no D/T or C/T dependence
"""
import json, math, os, glob, time, warnings
from sklearn.exceptions import ConvergenceWarning
warnings.filterwarnings("ignore", category=ConvergenceWarning)
import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, RBF, WhiteKernel
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import PolynomialFeatures

HERE = os.path.dirname(os.path.abspath(__file__))
LO = np.array([30.0, 0.25, 0.20]); HI = np.array([60.0, 0.50, 0.50])
TARGETS = ("Np", "Nq")


def scale(X): return (np.asarray(X, float) - LO) / (HI - LO)


def load(sets=None, ok_only=True):
    """Finished cases as a list of dicts (result.json without the plane field, plus 'plane' kept separately)."""
    rows = []
    for fn in sorted(glob.glob(os.path.join(HERE, "cases", "*", "result.json"))):
        r = json.load(open(fn))
        if sets and r["set"] not in sets: continue
        r["ok"] = bool(r["settled"]) and not r["zero_iteration_solves"]
        if ok_only and not r["ok"]: continue
        rows.append(r)
    return rows


def XY(rows, target):
    X = np.array([[r["angle"], r["d_t"], r["c_t"]] for r in rows]); y = np.array([r[target] for r in rows])
    return X, y


class GP:
    name = "Gaussian process"

    def __init__(self, seed=0, restarts=10):
        k = ConstantKernel(1.0, (1e-3, 1e3)) * RBF([0.5, 0.5, 0.5], (0.03, 100.0)) + WhiteKernel(1e-4, (1e-10, 1e-1))
        self.m = GaussianProcessRegressor(k, normalize_y=True, n_restarts_optimizer=restarts, random_state=seed)

    def fit(self, X, y): self.m.fit(scale(X), y); return self

    def predict(self, X, std=False):
        return self.m.predict(scale(X), return_std=std)

    def lengthscales(self):
        return self.m.kernel_.k1.k2.length_scale.tolist()


class RS:
    name = "Quadratic response surface"

    def __init__(self, ridge=1e-8): self.ridge = ridge; self.pf = PolynomialFeatures(2)

    def fit(self, X, y):
        A = self.pf.fit_transform(scale(X)); n = A.shape[1]
        self.c = np.linalg.solve(A.T @ A + self.ridge * np.eye(n), A.T @ y); return self

    def predict(self, X, std=False):
        p = self.pf.transform(scale(X)) @ self.c
        return (p, None) if std else p


class NN:
    name = "Neural network"

    def __init__(self, n=5):
        self.ms = [MLPRegressor(hidden_layer_sizes=(16, 16), activation="tanh", solver="lbfgs", alpha=1e-3, max_iter=20000, tol=1e-9, random_state=s) for s in range(n)]

    def fit(self, X, y):
        self.mu, self.sd = y.mean(), y.std() or 1.0
        for m in self.ms: m.fit(scale(X), (y - self.mu) / self.sd)
        return self

    def predict(self, X, std=False):
        P = np.array([m.predict(scale(X)) for m in self.ms]) * self.sd + self.mu
        return (P.mean(0), P.std(0)) if std else P.mean(0)


class BASE:
    name = "Published values"
    NP45, NQ = 1.27, 0.79

    def __init__(self, target): self.t = target

    def fit(self, X, y): return self

    def predict(self, X, std=False):
        th = np.radians(np.asarray(X, float)[:, 0])
        f = (2 * th / math.pi) ** 0.9 * np.sin(th) ** 1.6
        f45 = 0.5 ** 0.9 * math.sin(math.pi / 4) ** 1.6
        p = self.NP45 * f / f45 if self.t == "Np" else np.full(len(th), self.NQ)
        return (p, None) if std else p


def make(kind, target):
    return {"GP": GP, "RS": RS, "NN": NN}[kind]() if kind != "BASE" else BASE(target)


def metrics(y, p):
    e = np.asarray(p) - np.asarray(y); rel = e / np.asarray(y)
    return dict(rmse=float(np.sqrt(np.mean(e ** 2))), rmse_pct=float(100 * np.sqrt(np.mean(rel ** 2))),
                max_abs_pct=float(100 * np.max(np.abs(rel))), mean_pct=float(100 * np.mean(rel)), n=int(len(y)))
