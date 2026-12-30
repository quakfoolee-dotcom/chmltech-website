# ADS15 · Cyclic steady state and cycle optimization
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

ta = 40  # Adsorption duration (s)
tr = 180  # Regeneration duration (s)
ka = 0.035  # Adsorption rate parameter (s⁻¹)
kr = 0.024  # Regeneration rate parameter (s⁻¹)
mass = 120  # Dry adsorbent mass (kg)
dead = 30  # Nonproductive hold (s)

af = exp(-ka*ta)  # Adsorption relaxation factor (1)
bf = exp(-kr*tr)  # Regeneration relaxation factor (1)
contraction = af*bf  # Cycle contraction factor (1)
qstar = (bf*(1-af)*2+(1-bf)*0.2)/(1-contraction)  # Recurring start loading (mol/kg)
qend = 2+(qstar-2)*af  # Recurring adsorption endpoint (mol/kg)
wing = qend-qstar  # Recurring working capacity (mol/kg)
ncap = mass*wing  # Recovered amount per cycle (mol)
cyctime = ta+tr+dead  # Complete period (s)
prod = 3600*wing/cyctime  # Normalized productivity (mol/(kg h))
nconv = ceil(log(0.01)/log(contraction))  # Cycles to 1% initial state error (cycles)
q5 = qstar+(0.2-qstar)*contraction**5  # Loading after five cycles starting at q_L (mol/kg)
deriv = 3600*((ka*af*(1-bf)**2*1.8/(1-contraction)**2)*cyctime-wing)/(cyctime**2)  # Productivity slope versus adsorption time (mol/(kg h s))

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Adsorption relaxation factor (dimensionless) = ' + display(af))
print('Regeneration relaxation factor (dimensionless) = ' + display(bf))
print('Cycle contraction factor (dimensionless) = ' + display(contraction))
print('Recurring start loading (mol/kg) = ' + display(qstar))
print('Recurring adsorption endpoint (mol/kg) = ' + display(qend))
print('Recurring working capacity (mol/kg) = ' + display(wing))
print('Recovered amount per cycle (mol) = ' + display(ncap))
print('Complete period (s) = ' + display(cyctime))
print('Normalized productivity (mol/(kg h)) = ' + display(prod))
print('Cycles to 1% initial state error (cycles) = ' + display(nconv))
print('Loading after five cycles starting at q_L (mol/kg) = ' + display(q5))
print('Productivity slope versus adsorption time (mol/(kg h s)) = ' + display(deriv))
