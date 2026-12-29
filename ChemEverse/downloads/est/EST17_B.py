from math import sqrt, log, exp

# Recharge before outage (h)
lead = 0.5
# Critical load (kW)
critical = 180
# Outage duration (h)
hours = 4
# First-hour solar power (kW)
solar = 100
# AC charger draw (kW)
charger = 120
# AC discharge limit (kW)
ceiling = 220
# Protected reserve (kWh)
floor = 100
# Inventory at separation (kWh)
initial = 300+0.95*charger*lead
# AC energy above reserve (kWh)
usable = 0.95*(initial-floor)
# First-hour net load (kW)
first = critical-solar
# Required battery delivery (kWh)
required = first*1+critical*(hours-1)
# Energy margin (kWh)
margin = usable-required
# Power margin after sunset (kW)
powergap = ceiling-critical
# Power-limited opportunity (kWh)
possible = min(first,ceiling)*1+min(critical,ceiling)*(hours-1)
# Critical energy unserved (kWh)
unmet = required-min(usable,possible)
# Required initial inventory (kWh)
startneed = floor+required/0.95

print('Inventory at separation', format(initial, '.8g'), 'kWh')
print('AC energy above reserve', format(usable, '.8g'), 'kWh')
print('First-hour net load', format(first, '.8g'), 'kW')
print('Required battery delivery', format(required, '.8g'), 'kWh')
print('Energy margin', format(margin, '.8g'), 'kWh')
print('Power margin after sunset', format(powergap, '.8g'), 'kW')
print('Power-limited opportunity', format(possible, '.8g'), 'kWh')
print('Critical energy unserved', format(unmet, '.8g'), 'kWh')
print('Required initial inventory', format(startneed, '.8g'), 'kWh')
