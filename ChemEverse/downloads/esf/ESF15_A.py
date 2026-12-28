from math import log, sqrt, exp

# Recycle fraction (%)
recycle = 70.0
# Fixed-point iterations (count)
steps = 10.0
# Fresh water (kg/s)
fresh = 3.0
# Heat capacity (kJ/(kg K))
cp = 4.18
# Heater rise (K)
delta = 20.0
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
