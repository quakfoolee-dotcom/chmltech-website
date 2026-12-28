from math import log, sqrt, exp

# Flow through turbine (%)
split = 75.0
# LP heat demand (kW)
load = 4500.0
# Actual enthalpy drop (kJ/kg)
drop = 280.0
# Boiler efficiency (%)
eta = 85.0
# Grid primary efficiency (%)
grid = 45.0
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
