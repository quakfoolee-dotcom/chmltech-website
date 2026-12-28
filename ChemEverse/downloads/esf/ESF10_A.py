from math import log, sqrt, exp

# Exhaust inlet (°C)
hot = 540.0
# Gas capacity rate (kW/K)
cap = 36.0
# Minimum approach (K)
pinch = 20.0
# Feedwater (°C)
feed = 100.0
# Stack floor (°C)
target = 145.0
# Economizer rise (kJ/kg)
econ = 4.2*(200-feed)
# Upper-section limit (kg/s)
top = cap*(hot-200-pinch)/2300
# Cold-end limit (kg/s)
bottom = cap*(hot-max(target,feed+pinch))/(2300+econ)
# Maximum steam (kg/s)
steam = min(top,bottom)
# Gas after superheater (°C)
mid = hot-350*steam/cap
# Gas after evaporator (°C)
evap = hot-2300*steam/cap
# Stack exit (°C)
stack = evap-econ*steam/cap
# Incremental net power (kW)
power = steam*520
# Recovered heat (kW)
heat = cap*(hot-stack)
print("Upper-section limit", round(top, 5), "kg/s")
print("Cold-end limit", round(bottom, 5), "kg/s")
print("Maximum steam", round(steam, 5), "kg/s")
print("Stack exit", round(stack, 5), "°C")
print("Incremental net power", round(power, 5), "kW")
