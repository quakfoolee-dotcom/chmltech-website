from math import sqrt, log, exp

# Event load curtailed (kW)
shift = 180
# Recovery duration (h)
duration = 1
# Recovered energy fraction (1)
rebound = 1.05
# Underlying recovery load (kW)
base = 650
# Highest unaffected monthly demand (kW)
prior = 900
# Event energy rate (CAD/kWh)
price = 0.2
# Accepted event credit per curtailed kW (CAD/kW)
reward = 0.5
# Grid import ceiling (kW)
limit = 1100
# Event energy removed (kWh)
removed = 2*shift
# Recovery electricity (kWh)
added = removed*rebound
# Net electricity saved (kWh)
saving = removed-added
# Demand during event (kW)
peak = 1000-shift
# Demand during recovery (kW)
catchup = base+added/duration
# Original billed peak (kW)
old = max(1000,prior)
# Revised billed peak (kW)
new = max(max(peak,catchup),prior)
# Monthly demand charge avoided (CAD)
demand = 15*(old-new)
# Energy charge avoided (CAD)
variable = removed*price-added*0.08
# Bill saving with event credit (CAD)
total = demand+variable+reward*shift
# Monthly import headroom (kW)
headroom = limit-new

print('Event energy removed', format(removed, '.8g'), 'kWh')
print('Recovery electricity', format(added, '.8g'), 'kWh')
print('Net electricity saved', format(saving, '.8g'), 'kWh')
print('Demand during event', format(peak, '.8g'), 'kW')
print('Demand during recovery', format(catchup, '.8g'), 'kW')
print('Original billed peak', format(old, '.8g'), 'kW')
print('Revised billed peak', format(new, '.8g'), 'kW')
print('Monthly demand charge avoided', format(demand, '.8g'), 'CAD')
print('Energy charge avoided', format(variable, '.8g'), 'CAD')
print('Bill saving with event credit', format(total, '.8g'), 'CAD')
print('Monthly import headroom', format(headroom, '.8g'), 'kW')
