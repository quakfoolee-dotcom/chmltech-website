# ADS13 · Temperature swing adsorption (TSA)
# Synthetic example 3
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

regen = 350  # Regeneration temperature (K)
pa = 0.06  # Adsorption CO₂ partial pressure (bar)
pr = 0.01  # Regeneration CO₂ partial pressure (bar)
mass = 100  # Dry sorbent mass (kg)
hr = 0.75  # Sensible-heat recovery fraction (1)
heater = 25  # Net external heating power (kW)

br = 20*exp((30/0.008314462618)*(1/regen-1/298))  # Regeneration affinity (bar⁻¹)
qa = 2*20*pa/(1+20*pa)  # Adsorption loading (mol/kg)
qr = 2*br*pr/(1+br*pr)  # Residual hot loading (mol/kg)
released = 0.8*mass*(qa-qr)  # Released CO₂ (mol)
comass = 0.04401*released  # Released CO₂ mass (kg)
sens = mass*1.1*(regen-298)  # Gross sensible heat (kJ)
net_sens = (1-hr)*sens  # Unrecovered sensible heat (kJ)
des = released*30  # Heat of desorption (kJ)
loss = 0.12*sens  # Lumped heat loss (kJ)
total = net_sens+des+loss  # Net heat supplied (kJ)
specific = total/(1000*comass)  # Specific thermal duty (MJ/kg CO₂)
duration = total/(60*heater)  # Heater-equivalent time (min)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Regeneration affinity (bar⁻¹) = ' + display(br))
print('Adsorption loading (mol/kg) = ' + display(qa))
print('Residual hot loading (mol/kg) = ' + display(qr))
print('Released CO₂ (mol) = ' + display(released))
print('Released CO₂ mass (kg) = ' + display(comass))
print('Gross sensible heat (kJ) = ' + display(sens))
print('Unrecovered sensible heat (kJ) = ' + display(net_sens))
print('Heat of desorption (kJ) = ' + display(des))
print('Lumped heat loss (kJ) = ' + display(loss))
print('Net heat supplied (kJ) = ' + display(total))
print('Specific thermal duty (MJ/kg CO₂) = ' + display(specific))
print('Heater-equivalent time (min) = ' + display(duration))
