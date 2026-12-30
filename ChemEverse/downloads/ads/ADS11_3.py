# ADS11 · Pressure swing adsorption (PSA)
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

ph = 15  # Adsorption pressure (absolute) (bar)
pl = 1.5  # Regeneration pressure (absolute) (bar)
feed = 800  # Feed per bed-cycle (mol)
yco = 0.18  # Feed CO₂ fraction (1)
mass = 60  # Dry adsorbent mass (kg)
purge = 0.1  # Feed hydrogen lost to purge (1)

qh = 2.5*0.4*yco*ph/(1+0.4*yco*ph)  # High-pressure CO₂ loading (mol/kg)
ql = 2.5*0.4*0.1*pl/(1+0.4*0.1*pl)  # Low-pressure residual loading (mol/kg)
workcap = 0.7*(qh-ql)  # Effective cyclic swing (mol/kg)
capture = min(feed*yco,mass*workcap)  # Captured CO₂ inventory (mol)
slip = feed*yco-capture  # Exported impurity (mol)
nhprod = feed*(1-yco)*(1-purge)  # Net H₂ export (mol)
product = nhprod+slip  # Exported product (mol)
purity = 100*nhprod/product  # Average H₂ purity (%)
recovery = 100*nhprod/(feed*(1-yco))  # H₂ recovery (%)
tail = capture+feed*(1-yco)*purge  # Tail gas per cycle (mol)
closure = feed-product-tail  # Total balance residual (mol)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('High-pressure CO₂ loading (mol/kg) = ' + display(qh))
print('Low-pressure residual loading (mol/kg) = ' + display(ql))
print('Effective cyclic swing (mol/kg) = ' + display(workcap))
print('Captured CO₂ inventory (mol) = ' + display(capture))
print('Exported impurity (mol) = ' + display(slip))
print('Net H₂ export (mol) = ' + display(nhprod))
print('Exported product (mol) = ' + display(product))
print('Average H₂ purity (%) = ' + display(purity))
print('H₂ recovery (%) = ' + display(recovery))
print('Tail gas per cycle (mol) = ' + display(tail))
print('Total balance residual (mol) = ' + display(closure))
