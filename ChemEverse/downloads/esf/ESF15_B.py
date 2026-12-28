from math import log, sqrt, exp

# Recycle fraction (%)
recycle = 90
# Fixed-point iterations (count)
steps = 25
# Fresh water (kg/s)
fresh = 4
# Heat capacity (kJ/(kg K))
cp = 4.21
# Heater rise (K)
delta = 25
# Recycle split (–)
r = recycle/100
# True circulating flow (kg/s)
exact = fresh/(1-r)
# Iterated flow (kg/s)
flow = exact*(1-r**steps)
# Balance residual (kg/s)
resid = fresh*r**steps
# Remaining flow error (kg/s)
error = resid/(1-r)
# Iterated heater duty (kW)
heat = flow*cp*delta
# Unresolved heater duty (kW)
bias = error*cp*delta
# Relative error (%)
relative = 100*r**steps
print("Iterated flow", round(flow, 5), "kg/s")
print("Remaining flow error", round(error, 5), "kg/s")
print("Iterated heater duty", round(heat, 5), "kW")
print("Unresolved heater duty", round(bias, 5), "kW")
print("Relative error", round(relative, 5), "%")
