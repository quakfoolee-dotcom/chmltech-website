# WPN07 · Time-dependent reuse and equalization
# Synthetic example 2
from math import exp, log, log10, sqrt, tanh, sinh, cosh, atan, ceil, floor, pi

rate = 20  # Matched flow (m³/h)
delay = 4  # Demand delay (h)
usable = 60  # Usable tank capacity (m³)
heel = 40  # Mixed heel (m³)
startc = 20  # Initial concentration (mg/L)
retc = 120  # Source concentration (mg/L)

fill = min(8,delay)  # Fill duration (h)
span = rate*fill  # Required working volume (m³)
margin = usable-span  # Capacity margin (m³)
peak = heel+span  # Required peak liquid volume (m³)
overlap = 8-fill  # Overlap duration (h)
mixed = (heel*startc+span*retc)/peak  # Concentration after filling (mg/L)
endc = retc+(mixed-retc)*exp(-rate*overlap/peak)  # End concentration (mg/L)
mass = heel*(endc-startc)  # Change in stored solute (g)
average = retc-mass/(rate*8)  # Mean delivered concentration (mg/L)

from math import floor, log10
def display(x):
    if x == 0: return "0"
    if abs(x) < 0.01 or abs(x) >= 1e5: return f"{x:.3e}"
    places = min(4, max(0, 3 - floor(log10(abs(x)))))
    return f"{x:.{places}f}"

print('Fill duration (h) = ' + display(fill))
print('Required working volume (m³) = ' + display(span))
print('Capacity margin (m³) = ' + display(margin))
print('Required peak liquid volume (m³) = ' + display(peak))
print('Overlap duration (h) = ' + display(overlap))
print('Concentration after filling (mg/L) = ' + display(mixed))
print('End concentration (mg/L) = ' + display(endc))
print('Change in stored solute (g) = ' + display(mass))
print('Mean delivered concentration (mg/L) = ' + display(average))
