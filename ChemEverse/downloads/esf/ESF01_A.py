from math import log, sqrt, exp

# Fuel on LHV basis (kW)
fuel = 1500.0
# Boiler efficiency (%)
eta = 80.0
# Distribution loss (%)
pipe = 10.0
# On-spec output (t/h)
rate = 3.0
# Steam duty (kW)
steam = fuel*eta/100
# Boiler losses (kW)
stack = fuel-steam
# Distribution losses (kW)
loss = steam*pipe/100
# Useful process heat (kW)
heat = steam-loss
# Site efficiency (%)
system = 100*heat/fuel
# Purchased intensity (kWh/t)
intensity = fuel/rate
# Useful intensity (kWh/t)
service = heat/rate
print("Steam duty", round(steam, 5), "kW")
print("Distribution losses", round(loss, 5), "kW")
print("Useful process heat", round(heat, 5), "kW")
print("Site efficiency", round(system, 5), "%")
print("Purchased intensity", round(intensity, 5), "kWh/t")
