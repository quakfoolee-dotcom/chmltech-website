from math import log, sqrt, exp

# Low-load hours (h)
hours = 2500.0
# Low output (kW)
load = 400.0
# Idle fuel rate (kW)
base = 80.0
# Incremental fuel per heat (–)
slope = 1.12
# Validation week heat (MWh)
week = 98.0
# Low-load fuel (kW)
lo = base+slope*load
# High-load fuel (kW)
hi = base+slope*1000
# Annual delivered heat (MWh)
heat = (hours*load+(8000-hours)*1000)/1000
# Annual fuel (MWh)
fuel = (hours*lo+(8000-hours)*hi)/1000
# Seasonal efficiency (%)
eff = 100*heat/fuel
# Time-mean efficiency (%)
naive = 100*(hours*load/lo+(8000-hours)*1000/hi)/8000
# Week fuel forecast (MWh)
forecast = 168*base/1000+slope*week
# Forecast minus observed 125 MWh (MWh)
gap = forecast-125
print("Annual fuel", round(fuel, 5), "MWh")
print("Seasonal efficiency", round(eff, 5), "%")
print("Time-mean efficiency", round(naive, 5), "%")
print("Week fuel forecast", round(forecast, 5), "MWh")
print("Forecast minus observed 125 MWh", round(gap, 5), "MWh")
