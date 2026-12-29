from math import sqrt, log, exp

# Hot-layer temperature (°C)
hot = 90
# Initial hot fraction (1)
fraction = 0.6
# Water volume (m³)
volume = 50
# Return temperature (°C)
returnt = 40
# Minimum supply (°C)
minimum = 65
# Standby decay coefficient (1/h)
rate = 0.01
# Standby duration (h)
time = 5
# Volumetric draw (m³/h)
flow = 10
# Volume heat capacity (kWh/(m³ K))
constant = 1000*4.18/3600
# Hot-layer lift after idle (K)
lift = (hot-returnt)*exp(-rate*time)
# Mixed initial supply (°C)
mean = returnt+fraction*lift
# Heat above return (kWh)
total = constant*volume*fraction*lift
# Hot-layer supply margin (K)
margin = returnt+lift-minimum
# Displacement interval (h)
period = fraction*volume/flow
# Hot-layer thermal rate (kW)
power = constant*flow*lift
# Qualified mixed heat (kWh)
usable = constant*volume*max(0,mean-minimum)
# Qualified mixed duration (h)
duration = volume/flow*max(0,log((mean-returnt)/(minimum-returnt)))
# Volume for three-hour displacement (m³)
target = 3*flow/fraction

print('Volume heat capacity', format(constant, '.8g'), 'kWh/(m³ K)')
print('Hot-layer lift after idle', format(lift, '.8g'), 'K')
print('Mixed initial supply', format(mean, '.8g'), '°C')
print('Heat above return', format(total, '.8g'), 'kWh')
print('Hot-layer supply margin', format(margin, '.8g'), 'K')
print('Displacement interval', format(period, '.8g'), 'h')
print('Hot-layer thermal rate', format(power, '.8g'), 'kW')
print('Qualified mixed heat', format(usable, '.8g'), 'kWh')
print('Qualified mixed duration', format(duration, '.8g'), 'h')
print('Volume for three-hour displacement', format(target, '.8g'), 'm³')
