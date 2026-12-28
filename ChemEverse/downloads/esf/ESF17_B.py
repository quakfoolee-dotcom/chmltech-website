from math import log, sqrt, exp

# Average grid factor (kg CO₂e/MWh)
grid = 520
# Marginal grid factor (kg CO₂e/MWh)
marg = 710
# Heating COP (–)
cop = 2.2
# Gas efficiency (%)
eta = 92
# Gas factor on LHV (kg CO₂e/MWh)
gas = 200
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
