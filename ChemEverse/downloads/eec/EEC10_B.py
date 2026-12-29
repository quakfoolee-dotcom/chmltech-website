from math import sqrt, log, exp

# Running interval between cleans (h)
interval = 1000
# Fouling resistance growth relative to clean (1/h)
growth = 0.004
# Clean transfer units (1)
ntu = 2
# Clean added pressure drop (Pa)
drop = 600
# Cleaning outage per interval (h)
shutdown = 4
# Wet-feed water mass fraction (1)
moisture = 0.5
# Heater thermal efficiency (1)
eff = 0.8
# Wet feed for one tonne of product (kg)
feed = 900/(1-moisture)
# Water evaporated per tonne (kg)
evap = feed-1000
# Dryer thermal demand (kW)
duty = evap*3000/3600
# Relative added resistance at cleaning (1)
foul = growth*interval
# Cycle mean effectiveness (1)
avg = ntu*log(1+foul/(1+ntu))/foul
# Average recovered heat (kW)
heat = 4*75*avg
# Mean additional fan input (kW)
fan = 4*drop*(1+foul/2)/(1000*0.65)
# Annual on-spec production (t)
outputmass = 6000*interval/(interval+shutdown)
# Revised fuel intensity (kWh/t)
fuel = (duty-heat)/eff
# Net site energy saved per tonne (kWh/t)
saving = duty/eff-fuel-fan
# Annual matched-output saving (MWh)
annual = saving*outputmass/1000
# Annual production margin (t)
margin = outputmass-5900

print('Wet feed for one tonne of product', format(feed, '.8g'), 'kg')
print('Water evaporated per tonne', format(evap, '.8g'), 'kg')
print('Dryer thermal demand', format(duty, '.8g'), 'kW')
print('Relative added resistance at cleaning', format(foul, '.8g'), '1')
print('Cycle mean effectiveness', format(avg, '.8g'), '1')
print('Average recovered heat', format(heat, '.8g'), 'kW')
print('Mean additional fan input', format(fan, '.8g'), 'kW')
print('Annual on-spec production', format(outputmass, '.8g'), 't')
print('Revised fuel intensity', format(fuel, '.8g'), 'kWh/t')
print('Net site energy saved per tonne', format(saving, '.8g'), 'kWh/t')
print('Annual matched-output saving', format(annual, '.8g'), 'MWh')
print('Annual production margin', format(margin, '.8g'), 't')
