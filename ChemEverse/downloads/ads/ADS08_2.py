# ADS08 · Non-isothermal adsorption and thermal fronts
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

loading = 1  # Imposed loading increment (mol/kg)
heat = 30  # Positive heat of adsorption (kJ/mol)
capacitycp = 1.2  # Effective heat capacity (kJ/(kg·K))
duration = 15  # Loading duration (min)
conductance = 5  # Heat conductance per dry kg (W/(kg·K))
temp0 = 298  # Initial and sink temperature (K)

energy = loading*heat  # Heat released per dry kg (kJ/kg)
adiabatic = energy/capacitycp  # Adiabatic temperature rise (K)
minuteua = 0.06*conductance  # Specific conductance in minute units (kJ/(kg·min·K))
tauheat = capacitycp/minuteua  # Thermal time constant (min)
coolratio = duration/tauheat  # Loading/thermal time ratio (1)
risefinal = adiabatic*(1-exp(-coolratio))/coolratio  # End-of-loading temperature rise (K)
peaktemp = temp0+risefinal  # Endpoint absolute temperature (K)
affinity = exp(1000*heat/8.314*(1/peaktemp-1/temp0))  # Affinity ratio (1)
xp = 0.8*affinity  # Endpoint affinity-pressure product (1)
eqratio = 100*(xp/(1+xp))/(0.8/1.8)  # Equilibrium loading remaining (%)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Heat released per dry kg (kJ/kg) = ' + display(energy))
print('Adiabatic temperature rise (K) = ' + display(adiabatic))
print('Specific conductance in minute units (kJ/(kg·min·K)) = ' + display(minuteua))
print('Thermal time constant (min) = ' + display(tauheat))
print('Loading/thermal time ratio (dimensionless) = ' + display(coolratio))
print('End-of-loading temperature rise (K) = ' + display(risefinal))
print('Endpoint absolute temperature (K) = ' + display(peaktemp))
print('Affinity ratio (dimensionless) = ' + display(affinity))
print('Endpoint affinity-pressure product (dimensionless) = ' + display(xp))
print('Equilibrium loading remaining (%) = ' + display(eqratio))
