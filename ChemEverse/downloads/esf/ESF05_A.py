from math import log, sqrt, exp

# Supply temperature (K)
hot = 500.0
# Reference temperature (K)
env = 298.0
# Delivered heat (kW)
load = 1000.0
# Fuel chemical exergy per LHV (–)
ratio = 1.04
# Heater efficiency (%)
eff = 80.0
# Chemical exergy input (kW)
fuel = load*ratio*100/eff
# Heat exergy at supply (kW)
heat = load*(1-env/hot)
# Heat exergy at user 360 K (kW)
use = load*(1-env/360)
# Exported stack exergy (kW)
escape = (load*100/eff-load)*(1-env/370)
# First-stage destruction (kW)
burn = fuel-heat-escape
# Delivery destruction (kW)
transfer = heat-use
# Exergetic efficiency (%)
second = 100*use/fuel
print("Heat exergy at supply", round(heat, 5), "kW")
print("Exported stack exergy", round(escape, 5), "kW")
print("First-stage destruction", round(burn, 5), "kW")
print("Delivery destruction", round(transfer, 5), "kW")
print("Exergetic efficiency", round(second, 5), "%")
