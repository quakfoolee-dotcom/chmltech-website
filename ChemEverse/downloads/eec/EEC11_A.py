from math import sqrt, log, exp

# Area-weighted wall transmittance (W/(m² K))
wall = 0.45
# Operating infiltration rate (1/h)
leak = 0.25
# Junction transmittance (W/(m K))
bridges = 0.3
# Design outdoor temperature (°C)
weather = -15
# Daytime internal and solar gains (kW)
gains = 3
# Night setpoint (°C)
setback = 20
# Effective thermal capacitance (kWh/K)
store = 30
# Fabric conductance (W/K)
fabric = 300*wall+120*bridges+200
# Infiltration conductance (W/K)
air = 1200*leak*1.2*1005/3600
# Total heat loss coefficient (kW/K)
loss = (fabric+air)/1000
# Design space heating (kW)
peak = loss*(21-weather)
# Daytime balance temperature (°C)
balance = 21-gains/loss
# Daytime useful heating (kW)
day = max(0,loss*(21-5)-gains)
# Night useful heating (kW)
night = loss*(setback-0)
# Seasonal useful heat (MWh)
season = (day*1200+night*1800)/1000
# Thermal time constant (h)
tau = store/loss
# Time to reach setback (h)
coast = tau*log(21/setback)

print('Fabric conductance', format(fabric, '.8g'), 'W/K')
print('Infiltration conductance', format(air, '.8g'), 'W/K')
print('Total heat loss coefficient', format(loss, '.8g'), 'kW/K')
print('Design space heating', format(peak, '.8g'), 'kW')
print('Daytime balance temperature', format(balance, '.8g'), '°C')
print('Daytime useful heating', format(day, '.8g'), 'kW')
print('Night useful heating', format(night, '.8g'), 'kW')
print('Seasonal useful heat', format(season, '.8g'), 'MWh')
print('Thermal time constant', format(tau, '.8g'), 'h')
print('Time to reach setback', format(coast, '.8g'), 'h')
