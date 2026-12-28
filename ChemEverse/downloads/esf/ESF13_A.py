from math import log, sqrt, exp

# Process supply (°C)
sink = 85.0
# Source inlet (°C)
source = 40.0
# Source water (kg/s)
flow = 20.0
# Carnot fraction (%)
frac = 50.0
# Heat demand (kW)
load = 1200.0
# Refrigerant lift (K)
lift = sink-source+20
# Heating COP (–)
cop = (sink+278.15)*frac/(100*lift)
# Source limit (kW)
available = flow*4.18*10
# Heat pump duty (kW)
heat = min(load,available*cop/(cop-1))
# Electric input (kW)
power = heat/cop
# Extracted heat (kW)
draw = heat-power
# Supplemental heat (kW)
backup = load-heat
# Minimum source flow (kg/s)
needed = load*(1-1/cop)/41.8
print("Heating COP", round(cop, 5), "–")
print("Heat pump duty", round(heat, 5), "kW")
print("Electric input", round(power, 5), "kW")
print("Supplemental heat", round(backup, 5), "kW")
print("Minimum source flow", round(needed, 5), "kg/s")
