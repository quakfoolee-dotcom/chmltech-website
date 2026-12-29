from math import sqrt, log, exp

# Main electricity meter (MWh)
main = 500
# Shared electrical utility (MWh)
shared = 60
# Production share of shared utility (1)
assigned = 0.25
# Boiler gas on LHV basis (GJ)
fuel = 2700
# Boiler efficiency (1)
boiler = 0.8
# Distribution delivery fraction (1)
line = 0.9
# Purchased gas equivalent (MWh)
gas = fuel/3.6
# Total site purchases (MWh)
purchase = main+gas
# Electricity assigned to production (MWh)
allocated = 300+assigned*shared
# Other assigned electricity (MWh)
other = 80+(1-assigned)*shared
# Unassigned electricity (MWh)
missing = main-allocated-other
# Heat at boiler outlet (MWh)
steam = gas*boiler
# Heat delivered at process battery limit (MWh)
useful = steam*line
# Boiler losses (MWh)
stack = gas-steam
# Distribution losses (MWh)
network = steam-useful
# Assigned process energy at point of delivery (MWh)
burden = allocated+useful
# Electrical residual relative to main (%)
fraction = 100*missing/main

print('Purchased gas equivalent', format(gas, '.8g'), 'MWh')
print('Total site purchases', format(purchase, '.8g'), 'MWh')
print('Electricity assigned to production', format(allocated, '.8g'), 'MWh')
print('Other assigned electricity', format(other, '.8g'), 'MWh')
print('Unassigned electricity', format(missing, '.8g'), 'MWh')
print('Heat at boiler outlet', format(steam, '.8g'), 'MWh')
print('Heat delivered at process battery limit', format(useful, '.8g'), 'MWh')
print('Boiler losses', format(stack, '.8g'), 'MWh')
print('Distribution losses', format(network, '.8g'), 'MWh')
print('Assigned process energy at point of delivery', format(burden, '.8g'), 'MWh')
print('Electrical residual relative to main', format(fraction, '.8g'), '%')
