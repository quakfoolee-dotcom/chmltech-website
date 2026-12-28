from math import log, sqrt, exp

# Average grid factor (kg CO₂e/MWh)
grid = 75.0
# Marginal grid factor (kg CO₂e/MWh)
marg = 480.0
# Heating COP (–)
cop = 3.0
# Gas efficiency (%)
eta = 85.0
# Gas factor on LHV (kg CO₂e/MWh)
gas = 190.0
# Boiler intensity (kg CO₂e/MWh)
boiler = 100*gas/eta
# Resistance intensity (kg CO₂e/MWh)
electric = grid/0.98
# Heat pump average (kg CO₂e/MWh)
pump = grid/cop
# Marginal avoided (kg CO₂e/MWh)
delta = boiler-marg/cop
# Break-even grid factor (kg CO₂e/MWh)
cut = boiler*cop
# Average avoided (kg CO₂e/MWh)
saving = boiler-pump
print("Resistance intensity", round(electric, 5), "kg CO₂e/MWh")
print("Heat pump average", round(pump, 5), "kg CO₂e/MWh")
print("Marginal avoided", round(delta, 5), "kg CO₂e/MWh")
print("Break-even grid factor", round(cut, 5), "kg CO₂e/MWh")
print("Average avoided", round(saving, 5), "kg CO₂e/MWh")
