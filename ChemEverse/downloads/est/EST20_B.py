from math import sqrt, log, exp

# Real import ceiling (kW)
grid = 1127
# Charging efficiency (1)
charge = 0.95
# Discharge efficiency (1)
discharge = 0.95
# Additional peak auxiliaries (kW)
extra = 0
# Daytime electrical reduction (kW)
save = 0
# Peak block demand (kW)
peak = 1206.25+extra
# Day block demand (kW)
day = 1131.25-save
# Night block demand (kW)
night = 810+460/1.9+(740-460*2.9/1.9)/0.98
# Peak AC discharge needed (kW)
over = peak-grid
# Weekly AC deficit (kWh)
deficit = 28*over+63*max(0,day-grid)+77*max(0,night-grid)
# AC recharge headroom (kWh)
spare = 63*max(0,grid-day)+77*max(0,grid-night)
# Maximum AC return (kWh)
returnable = spare*charge*discharge
# Weekly deficit after recharge (kWh)
gap = deficit-returnable
# Additional AC input needed (kWh)
makeup = max(0,gap)/(charge*discharge)

print('Peak block demand', format(peak, '.8g'), 'kW')
print('Day block demand', format(day, '.8g'), 'kW')
print('Night block demand', format(night, '.8g'), 'kW')
print('Peak AC discharge needed', format(over, '.8g'), 'kW')
print('Weekly AC deficit', format(deficit, '.8g'), 'kWh')
print('AC recharge headroom', format(spare, '.8g'), 'kWh')
print('Maximum AC return', format(returnable, '.8g'), 'kWh')
print('Weekly deficit after recharge', format(gap, '.8g'), 'kWh')
print('Additional AC input needed', format(makeup, '.8g'), 'kWh')
