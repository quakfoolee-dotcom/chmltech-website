"""A physics-informed neural network (PINN) for c' = c''/Pe on 0 < x < 1,
c(0) = 0, c(1) = 1, checked against the exact solution and finite differences.
Chmltech Online Journal, Vol. 106 (PINN paper), appendix.

Needs Python 3 with NumPy, SciPy and PyTorch (CPU is enough).
Usage: python3 pinn_appendix.py [Pe] [seed]
Try Pe = 10 (the PINN works), then Pe = 200 (it fails, while the
finite-difference solve still takes about a millisecond).
"""
import sys, time
import numpy as np, torch
import scipy.sparse as sp, scipy.sparse.linalg as spl

pe = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
torch.manual_seed(seed); torch.set_num_threads(1)
exact = lambda x: np.expm1(pe * x) / np.expm1(pe)
f64 = torch.float64

# --- the PINN: a small network c(x), trained so that the equation
#     and the boundary values hold ---------------------------------
net = torch.nn.Sequential(
    torch.nn.Linear(1, 32), torch.nn.Tanh(),
    torch.nn.Linear(32, 32), torch.nn.Tanh(),
    torch.nn.Linear(32, 32), torch.nn.Tanh(),
    torch.nn.Linear(32, 1)).double()
# collocation points, and the two boundary points with their values
x = torch.linspace(0, 1, 201, dtype=f64).reshape(-1, 1)
x.requires_grad_(True)
xb = torch.tensor([[0.0], [1.0]], dtype=f64)
cb = torch.tensor([[0.0], [1.0]], dtype=f64)


def loss():
    c = net(x)
    grad = lambda f: torch.autograd.grad(f.sum(), x, create_graph=True)[0]
    dc = grad(c)                       # c'
    d2c = grad(dc)                     # c''
    eq = ((dc - d2c / pe) ** 2).mean()           # the equation
    bc = ((net(xb) - cb) ** 2).mean()            # the boundaries
    return eq + bc


t0 = time.process_time()
adam = torch.optim.Adam(net.parameters(), lr=1e-3)
for i in range(5000):
    adam.zero_grad(); L = loss(); L.backward(); adam.step()
lbfgs = torch.optim.LBFGS(net.parameters(), max_iter=2000,
                          tolerance_grad=1e-12, tolerance_change=1e-15,
                          history_size=50, line_search_fn="strong_wolfe")


def closure():
    lbfgs.zero_grad(); L = loss(); L.backward(); return L


lbfgs.step(closure)
t_pinn = time.process_time() - t0
xt = np.linspace(0, 1, 2001)
with torch.no_grad():
    c_pinn = net(torch.tensor(xt).reshape(-1, 1)).numpy().ravel()


# --- the conventional solve: central differences on n nodes ----------
def fd(n):
    h = 1.0 / (n - 1); m = n - 2; D = 1.0 / pe
    lo, di, up = -D / h**2 - 1 / (2 * h), 2 * D / h**2, -D / h**2 + 1 / (2 * h)
    A = sp.diags([lo * np.ones(m - 1), di * np.ones(m), up * np.ones(m - 1)],
                 [-1, 0, 1], format="csc")
    b = np.zeros(m); b[-1] = -up
    return np.concatenate([[0.0], spl.spsolve(A, b), [1.0]])


print(f"Pe = {pe:g}; final loss {float(loss().detach()):.2e}")
err = np.max(np.abs(c_pinn - exact(xt)))
print(f"PINN: max error {err:.1e} in {t_pinn:.1f} s of CPU")
fd(161)                                # warm-up call, not timed
for n in (161, 641, 2561):
    t0 = time.process_time(); c = fd(n); t = time.process_time() - t0
    err = np.max(np.abs(np.interp(xt, np.linspace(0, 1, n), c) - exact(xt)))
    print(f"FD {n:5d} nodes: max error {err:.1e} in {t * 1000:.2f} ms of CPU")
