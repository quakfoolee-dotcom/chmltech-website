from math import sqrt, log, exp

# Extra start-up demand (kW)
boost = 600
# Start-up duration (min)
minutes = 10
# Fraction of pulse in first block (1)
overlap = 0.5
# Monthly demand price (CAD/kW)
rate = 18
# Prior demand ratchet floor (kW)
prior = 1100
# Energy price (CAD/MWh)
price = 90
# Extra start energy (kWh)
added = boost*minutes/60
# First 15-minute average (kW)
first = 900+added*overlap/0.25
# Second 15-minute average (kW)
second = 900+added*(1-overlap)/0.25
# Largest monthly block average (kW)
peak = max(1000,max(first,second))
# Billable demand (kW)
billed = max(prior,peak)
# Monthly energy charge (CAD)
energy = (400+added/1000)*price
# Monthly demand charge (CAD)
demand = billed*rate
# Total monthly bill (CAD)
bill = energy+demand+500
# Incremental cost of the pulse (CAD)
extra = added*price/1000+(billed-max(1000,prior))*rate

print('Extra start energy', format(added, '.8g'), 'kWh')
print('First 15-minute average', format(first, '.8g'), 'kW')
print('Second 15-minute average', format(second, '.8g'), 'kW')
print('Largest monthly block average', format(peak, '.8g'), 'kW')
print('Billable demand', format(billed, '.8g'), 'kW')
print('Monthly energy charge', format(energy, '.8g'), 'CAD')
print('Monthly demand charge', format(demand, '.8g'), 'CAD')
print('Total monthly bill', format(bill, '.8g'), 'CAD')
print('Incremental cost of the pulse', format(extra, '.8g'), 'CAD')
