from math import log, sqrt, exp

# Annual full-load hours (h)
hours = 2300
# Real discount rate (%)
rate = 9
# Electricity (CAD/MWh)
price = 114
# Seasonal COP (–)
cop = 2.4
# Incremental installed cost (kCAD)
capital = 870
# Real discount fraction (–)
r = rate/100
# 15-year annuity factor (y)
ann = (1-(1+r)**(-15))/r
# Present fixed cost (kCAD)
fixed = capital+100/(1+r)**8+12*ann
# Present heat at 1 MW (MWh)
heat = hours*ann
# Levelized cost above sunk assets (CAD/MWh)
level = 1000*fixed/heat+price/cop
# Break-even power price (CAD/MWh)
switch = (65-1000*fixed/heat)*cop
# NPV vs purchased heat (kCAD)
npv = (65-level)*heat/1000
print("Present fixed cost", round(fixed, 5), "kCAD")
print("Present heat at 1 MW", round(heat, 5), "MWh")
print("Levelized cost above sunk assets", round(level, 5), "CAD/MWh")
print("Break-even power price", round(switch, 5), "CAD/MWh")
print("NPV vs purchased heat", round(npv, 5), "kCAD")
