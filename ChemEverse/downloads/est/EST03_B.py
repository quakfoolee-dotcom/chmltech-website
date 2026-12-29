from math import sqrt, log, exp

# Open-circuit cell voltage (V)
emf = 3.6
# Effective cell resistance (mΩ)
resist = 12
# Parallel strings (1)
strings = 12
# Current ceiling per string (A)
amps = 60
# Reactive obligation (kvar)
reactive = 100
# Auxiliary draw (kW)
aux = 10
# Cut-off current (A)
saglimit = 1000*(emf-3)/resist
# Limiting string current (A)
current = min(amps,saglimit)
# Loaded cell voltage (V)
cell = emf-current*resist/1000
# DC bus at cell limit (V)
bus = 240*cell
# Available terminal power (kW)
dc = bus*strings*current/1000
# Cell loss at DC limit (kW)
heat = 240*strings*current**2*resist/1000000
# Inverter active ceiling (kW)
circle = sqrt(500**2-reactive**2)
# Potential converted power (kW)
converted = 0.97*dc
# Net AC ceiling (kW)
net = min(converted,circle)-aux
# Converter headroom at DC limit (kW)
spread = circle-converted

print('Cut-off current', format(saglimit, '.8g'), 'A')
print('Limiting string current', format(current, '.8g'), 'A')
print('Loaded cell voltage', format(cell, '.8g'), 'V')
print('DC bus at cell limit', format(bus, '.8g'), 'V')
print('Available terminal power', format(dc, '.8g'), 'kW')
print('Cell loss at DC limit', format(heat, '.8g'), 'kW')
print('Inverter active ceiling', format(circle, '.8g'), 'kW')
print('Potential converted power', format(converted, '.8g'), 'kW')
print('Net AC ceiling', format(net, '.8g'), 'kW')
print('Converter headroom at DC limit', format(spread, '.8g'), 'kW')
