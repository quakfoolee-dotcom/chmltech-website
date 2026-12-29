from math import sqrt, log, exp

# New connected lighting power (kW)
led = 12
# Additional use relative to controlled hours (%)
rebound = 70
# Scheduled hours removed (%)
control = 25
# Share of lighting change in heating hours (1)
heat = 0.8
# Lighting heat reaching conditioned zones (1)
fraction = 0.9
# Seasonal gas heating efficiency (1)
boiler = 0.75
# Cooling coefficient of performance (1)
cool = 3.5
# Controlled lighting hours (h)
clock = 4000*(1-control/100)
# Actual lighting hours (h)
hours = clock*(1+rebound/100)
# New lighting electricity (MWh)
new = led*hours/1000
# Direct electricity saved (MWh)
direct = 24*4000/1000-new
# Reduction in indoor heat gain (MWh)
zone = direct*fraction
# Additional gas input (MWh)
gas = zone*heat/boiler
# Cooling electricity avoided (MWh)
chiller = zone*0.20/cool
# Total electricity saved (MWh)
electric = direct+chiller
# Net site energy saved (MWh)
net = electric-gas
# Rebound at lighting break-even (%)
threshold = 100*(96000/(led*clock)-1)

print('Controlled lighting hours', format(clock, '.8g'), 'h')
print('Actual lighting hours', format(hours, '.8g'), 'h')
print('New lighting electricity', format(new, '.8g'), 'MWh')
print('Direct electricity saved', format(direct, '.8g'), 'MWh')
print('Reduction in indoor heat gain', format(zone, '.8g'), 'MWh')
print('Additional gas input', format(gas, '.8g'), 'MWh')
print('Cooling electricity avoided', format(chiller, '.8g'), 'MWh')
print('Total electricity saved', format(electric, '.8g'), 'MWh')
print('Net site energy saved', format(net, '.8g'), 'MWh')
print('Rebound at lighting break-even', format(threshold, '.8g'), '%')
