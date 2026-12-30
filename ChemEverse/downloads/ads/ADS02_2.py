# ADS02 · Adsorption isotherms and model discrimination
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

p = 12  # Pressure (bar)
b = 0.5  # Affinity (bar⁻¹)
qs = 5  # Saturation loading (mol/kg)
n = 0.65  # Comparison exponent n=t (1)

x = b*p  # Scaled pressure (1)
ql = qs*x/(1+x)  # Langmuir loading (mol/kg)
qf = qs*x**n  # Freundlich trend (mol/kg)
qsi = qs*x**n/(1+x**n)  # Sips loading (mol/kg)
qt = qs*x/(1+x**n)**(1/n)  # Toth loading (mol/kg)
slope = qs*b/(1+x**n)**(1/n+1)  # Toth local derivative (mol/(kg·bar))
elastic = p*slope/qt  # Toth elasticity (1)
spread = max(ql,qsi,qt)-min(ql,qsi,qt)  # Spread of saturating models (mol/kg)
qtlo = qs*b*0.1/(1+(b*0.1)**n)**(1/n)  # Toth residual at 0.1 bar (mol/kg)
swing = qt-qtlo  # Toth equilibrium swing (mol/kg)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Scaled pressure (dimensionless) = ' + display(x))
print('Langmuir loading (mol/kg) = ' + display(ql))
print('Freundlich trend (mol/kg) = ' + display(qf))
print('Sips loading (mol/kg) = ' + display(qsi))
print('Toth loading (mol/kg) = ' + display(qt))
print('Toth local derivative (mol/(kg·bar)) = ' + display(slope))
print('Toth elasticity (dimensionless) = ' + display(elastic))
print('Spread of saturating models (mol/kg) = ' + display(spread))
print('Toth residual at 0.1 bar (mol/kg) = ' + display(qtlo))
print('Toth equilibrium swing (mol/kg) = ' + display(swing))
