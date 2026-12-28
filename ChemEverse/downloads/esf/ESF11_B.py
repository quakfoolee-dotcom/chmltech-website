from math import log, sqrt, exp

# Flow through turbine (%)
split = 100
# LP heat demand (kW)
load = 6000
# Actual enthalpy drop (kJ/kg)
drop = 350
# Boiler efficiency (%)
eta = 90
# Grid primary efficiency (%)
grid = 60
# Mixed LP enthalpy (kJ/kg)
mix = 3200-drop*split/100
# HP steam needed (kg/s)
flow = load/(mix-500)
# Turbine flow (kg/s)
turb = flow*split/100
# Valve flow (kg/s)
valve = flow-turb
# Generator export (kW)
power = turb*drop*0.96
# Extra fuel input (kW)
extra = (flow*2700-load)*100/eta
# Primary energy avoided (kW)
saved = power*100/grid-extra
print("HP steam needed", round(flow, 5), "kg/s")
print("Valve flow", round(valve, 5), "kg/s")
print("Generator export", round(power, 5), "kW")
print("Extra fuel input", round(extra, 5), "kW")
print("Primary energy avoided", round(saved, 5), "kW")
