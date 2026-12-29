from math import sqrt, log, exp

# Outdoor humidity ratio (g/kg dry air)
humidity = 18
# Added pressure per air path (Pa)
drop = 250
# Outdoor dry-bulb temperature (°C)
outdoor = 32
# Balanced dry-air mass flow per path (kg/s)
flow = 4
# Sensible effectiveness (1)
sensible = 0.7
# Moisture effectiveness (1)
latent = 0.65
# Cooling coefficient of performance (1)
cop = 3.5
# Fan and motor efficiency (1)
eff = 0.65
# Supply after recovery (°C)
dry = outdoor-sensible*(outdoor-24)
# Supply humidity ratio after recovery (g/kg dry air)
wet = humidity-latent*(humidity-10)
# Outdoor enthalpy (kJ/kg dry air)
hin = 1.006*outdoor+humidity*(2501+1.86*outdoor)/1000
# Leaving enthalpy (kJ/kg dry air)
hout = 1.006*dry+wet*(2501+1.86*dry)/1000
# Sensible recovery (kW)
heat = flow*(1.006+0.00186*humidity)*(outdoor-dry)
# Moisture contribution (kW)
water = flow*(humidity-wet)*(2501+1.86*dry)/1000
# Cooling load avoided (kW)
coil = flow*(hin-hout)
# Compressor power avoided (kW)
compressor = coil/cop
# Added fan input (kW)
fans = 2*flow*drop/(1.16*eff*1000)
# Net electricity reduction (kW)
net = compressor-fans
# Break-even pressure per path (Pa)
ceiling = compressor*1000*1.16*eff/(2*flow)

print('Supply after recovery', format(dry, '.8g'), '°C')
print('Supply humidity ratio after recovery', format(wet, '.8g'), 'g/kg dry air')
print('Outdoor enthalpy', format(hin, '.8g'), 'kJ/kg dry air')
print('Leaving enthalpy', format(hout, '.8g'), 'kJ/kg dry air')
print('Sensible recovery', format(heat, '.8g'), 'kW')
print('Moisture contribution', format(water, '.8g'), 'kW')
print('Cooling load avoided', format(coil, '.8g'), 'kW')
print('Compressor power avoided', format(compressor, '.8g'), 'kW')
print('Added fan input', format(fans, '.8g'), 'kW')
print('Net electricity reduction', format(net, '.8g'), 'kW')
print('Break-even pressure per path', format(ceiling, '.8g'), 'Pa')
