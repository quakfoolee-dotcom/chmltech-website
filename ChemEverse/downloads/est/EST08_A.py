from math import sqrt, log, exp

# Charge bed temperature (K)
temp = 430
# Water vapour partial pressure (kPa)
vap = 10
# Effective rate coefficient (1/h)
rate = 0.7
# Charge interval (h)
duration = 3
# Cyclable water equivalent (kmol)
amount = 36
# Heat after warm-up and losses (kW)
duty = 240
# Useful recovery fraction (1)
fraction = 0.8
# Equilibrium pressure (kPa)
saturation = 10*exp(65000/8.314*(1/400-1/temp))
# Equilibrium temperature (K)
threshold = 1/(1/400-8.314/65000*log(vap/10))
# Regeneration margin (K)
margin = temp-threshold
# Forward driving factor (1)
force = max(0,1-vap/saturation)
# Kinetic ceiling (1)
kinetic = 1-exp(-rate*force*duration)
# Full reaction inventory (kWh)
capacity = amount*65000/3600
# Available reaction heat (kWh)
budget = duty*duration
# Stored chemical energy (kWh)
stored = min(kinetic*capacity,budget)
# Conversion ceiling (1)
extent = stored/capacity
# Useful heat ceiling (kWh)
usable = stored*fraction

print('Equilibrium pressure', format(saturation, '.8g'), 'kPa')
print('Equilibrium temperature', format(threshold, '.8g'), 'K')
print('Regeneration margin', format(margin, '.8g'), 'K')
print('Forward driving factor', format(force, '.8g'), '1')
print('Kinetic ceiling', format(kinetic, '.8g'), '1')
print('Full reaction inventory', format(capacity, '.8g'), 'kWh')
print('Available reaction heat', format(budget, '.8g'), 'kWh')
print('Stored chemical energy', format(stored, '.8g'), 'kWh')
print('Conversion ceiling', format(extent, '.8g'), '1')
print('Useful heat ceiling', format(usable, '.8g'), 'kWh')
