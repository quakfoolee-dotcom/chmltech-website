# ADS09 · Multicomponent breakthrough and competitive displacement
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

sites = 1.2  # Site saturation capacity (mol/kg)
weakact = 0.8  # Weak-species affinity × concentration (1)
strongact = 5  # Competitor affinity × concentration (1)
releasetime = 10  # Release time constant (min)
inspecttime = 10  # Time after step (min)

qold = sites*weakact/(1+weakact)  # Initial W loading (mol/kg)
qnew = sites*weakact/(1+weakact+strongact)  # New equilibrium W loading (mol/kg)
qstrong = sites*strongact/(1+weakact+strongact)  # New equilibrium S loading (mol/kg)
potential = 10*(qold-qnew)  # Total displaced W inventory (mol)
remaining = qnew+(qold-qnew)*exp(-inspecttime/releasetime)  # Instantaneous W loading (mol/kg)
release = potential/releasetime*exp(-inspecttime/releasetime)  # Instantaneous W release rate (mol/min)
outrate = 0.2+release  # Outlet W molar flow (mol/min)
rollup = outrate/0.2  # Outlet/feed W ratio (1)
peak = 1+potential/(0.2*releasetime)  # Initial peak ratio (1)
integrated = potential*(1-exp(-inspecttime/releasetime))  # Cumulative excess W at inspection (mol)
balance = 10*(qold-remaining)  # Released solid inventory check (mol)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Initial W loading (mol/kg) = ' + display(qold))
print('New equilibrium W loading (mol/kg) = ' + display(qnew))
print('New equilibrium S loading (mol/kg) = ' + display(qstrong))
print('Total displaced W inventory (mol) = ' + display(potential))
print('Instantaneous W loading (mol/kg) = ' + display(remaining))
print('Instantaneous W release rate (mol/min) = ' + display(release))
print('Outlet W molar flow (mol/min) = ' + display(outrate))
print('Outlet/feed W ratio (dimensionless) = ' + display(rollup))
print('Initial peak ratio (dimensionless) = ' + display(peak))
print('Cumulative excess W at inspection (mol) = ' + display(integrated))
print('Released solid inventory check (mol) = ' + display(balance))
