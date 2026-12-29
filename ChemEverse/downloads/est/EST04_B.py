from math import sqrt, log, exp

# Equivalent full cycles per year (1/year)
cycles = 250
# Assessment age (year)
age = 8
# Calendar coefficient (1/√year)
cal = 0.03
# Cycle loss per 1,000 EFC (1)
rate = 0.04
# Resistance rise per 1,000 EFC (1)
growth = 0.2
# Required energy per event (kWh)
demand = 600
# Required peak power (kW)
power = 400
# Annual cycling penalty (1/year)
slope = rate*cycles/1000
# Retained fraction (1)
fade = 1-cal*sqrt(age)-slope*age
# AC energy at age (kWh)
energy = 760*fade
# Linear calendar estimate (kWh)
alternative = 760*(1-cal*age/sqrt(10)-slope*age)
# Annual resistance rise (1/year)
rise = growth*cycles/1000
# AC power at age (kW)
ceiling = 500/(1+rise*age)
# Permitted energy loss (1)
budget = 1-demand/760
# Energy crossover age (year)
etime = (2*budget/(sqrt(cal**2+4*slope*budget)+cal))**2
# Power crossover age (year)
ptime = (500/power-1)/rise
# Service credited (year)
life = min(age,min(etime,ptime))
# Credited AC throughput (MWh)
throughput = cycles*life*0.95

print('Annual cycling penalty', format(slope, '.8g'), '1/year')
print('Retained fraction', format(fade, '.8g'), '1')
print('AC energy at age', format(energy, '.8g'), 'kWh')
print('Linear calendar estimate', format(alternative, '.8g'), 'kWh')
print('Annual resistance rise', format(rise, '.8g'), '1/year')
print('AC power at age', format(ceiling, '.8g'), 'kW')
print('Permitted energy loss', format(budget, '.8g'), '1')
print('Energy crossover age', format(etime, '.8g'), 'year')
print('Power crossover age', format(ptime, '.8g'), 'year')
print('Service credited', format(life, '.8g'), 'year')
print('Credited AC throughput', format(throughput, '.8g'), 'MWh')
