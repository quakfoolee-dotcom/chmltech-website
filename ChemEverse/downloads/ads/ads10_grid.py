"""ADS10 supplemental repeated finite-volume integration and grid verification.

Synthetic isothermal, incompressible, linear-equilibrium packed-bed model.
The variable y is c/C0. All dimensional inputs use SI. R is dimensionless.
Mass balances use normalized inventory in metres (divide physical moles by
epsilon*C0*A). A constant inlet flux u (feed y=1) and zero-dispersive-flux
outlet are used. Python standard library only. No operating recommendation.
"""
from math import log2, ceil
import csv
from pathlib import Path


def integrate(n, *, length=1.0, u=0.02, D=5e-5, R=2.0, end=100.0, safety=0.45):
    """Return cell means, mass closure, boundary integral and step count."""
    if n < 2 or min(length,u,R,end,safety) <= 0 or D < 0 or safety > 1:
        raise ValueError("Invalid model parameters or explicit positivity safety")
    h = length/n
    dt_bound = R/(u/h+2*D/h**2)
    steps = max(1,ceil(end/(safety*dt_bound)))
    dt = end/steps
    a, b = u*dt/(R*h), D*dt/(R*h*h)
    assert a+2*b <= 1+1e-12
    y = [0.0]*n
    inlet_integral, outlet_integral = 0.0, 0.0
    for _ in range(steps):
        g = [u] + [u*y[i]-D*(y[i+1]-y[i])/h for i in range(n-1)] + [u*y[-1]]
        inlet_integral += dt*g[0]
        outlet_integral += dt*g[-1]
        y = [y[i]+dt/(R*h)*(g[i]-g[i+1]) for i in range(n)]
    assert min(y) >= -1e-12 and max(y) <= 1+1e-12
    inventory = R*h*sum(y)
    residual = inventory-(inlet_integral-outlet_integral)
    assert abs(residual)<1e-9
    return dict(y=y,steps=steps,dt=dt,h=h,residual=residual,
                outlet=y[-1],inventory=inventory,net_flux=inlet_integral-outlet_integral)


def restrict(fine):
    """Conservative adjacent-pair average onto half as many cells."""
    assert len(fine)%2 == 0
    return [(fine[i]+fine[i+1])/2 for i in range(0,len(fine),2)]


def l1(a,b):
    """Length-normalized integral of absolute differences for uniform cells."""
    assert len(a)==len(b)
    return sum(abs(x-y) for x,y in zip(a,b))/len(a)


def exact_advection(n,length=1.0,u=0.02,R=2.0,end=65.0):
    """Analytic zero-dispersion step: front at u*t/R; exact cell averages."""
    h=length/n
    z_front=u*end/R
    return [min(1.0,max(0.0,(z_front-i*h)/h)) for i in range(n)]


def benchmark(out=None):
    # At 65 s the pure-advection front is inside the bed, providing an
    # independent analytic limiting test without an exit boundary effect.
    sizes=[25,50,100,200,400]
    print("Pure advection against exact moving step")
    previous=None
    for n in sizes:
        r=integrate(n,D=0,end=65)
        error=l1(r['y'],exact_advection(n))
        order="—" if previous is None else f"{log2(previous/error):.3f}"
        print(f"N={n:4d}   error={error:.6g}  observed order={order}   mass residual={r['residual']:.3e}")
        if previous is not None: assert error<previous
        previous=error
    print("\nWith physical dispersion: independent fine-grid comparison")
    rows=[]; results={n:integrate(n) for n in sizes}
    for i,n in enumerate(sizes):
        r=results[n]
        grid_error=l1(r['y'],restrict(results[2*n]['y'])) if i<len(sizes)-1 else None
        t_ref=integrate(n,safety=.225)
        time_difference=l1(r['y'],t_ref['y'])
        row=dict(cells=n,dt_s=r['dt'],outlet_ratio_at_100s=r['outlet'],
                 inventory_m=r['inventory'],net_boundary_m=r['net_flux'],
                 mass_residual_m=r['residual'],grid_L1_difference=grid_error,
                 half_step_L1_difference=time_difference)
        rows.append(row)
        print(row)
    for i in range(len(rows)-2):
        assert rows[i+1]['grid_L1_difference']<rows[i]['grid_L1_difference']
    if out:
        with open(out,"w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print("\nMass and independent limiting-case checks passed. ")
    print("Grid dependence remains quantified, and an independent experimental validation is still required.")
    return rows


if __name__ == "__main__":
    import sys
    benchmark(Path(sys.argv[1]) if len(sys.argv)>1 else None)
