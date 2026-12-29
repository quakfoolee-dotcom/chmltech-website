from math import sqrt, log, exp

# Overall air pressure ratio (1)
ratio = 25
# Air inlet to each expander (K)
hot = 300
# Air throughput (t)
air = 20
# Water transferred (m³)
volume = 3000
# Initial gross head (m)
head = 180
# Head decrease over draw (m)
drop = 40
# Head loss per pass (m)
loss = 8
# Mean gross head (m)
mean = head-drop/2
# Pump electrical input (kWh)
pump = 9.81*volume*(mean+loss)/(3600*0.88)
# Hydro electrical output (kWh)
hydro = 9.81*volume*(mean-loss)*0.90/3600
# Stage temperature ratio (1)
factor = ratio**(1/7)
# Air heat capacity (kWh/K)
thermal = air*1000*1.005/3600
# Compression electricity (kWh)
work = 2*thermal*300*(factor-1)/0.8
# Stage outlet temperature (K)
cold = hot*(1-0.85*(1-1/factor))
# Air electrical output (kWh)
output = 2*thermal*(hot-cold)
# External heating duty (kWh)
outside = thermal*(hot-300+hot-cold)
# Heater fuel input on LHV basis (kWh)
fuel = outside/0.9
# Air output per charging electricity (%)
apparent = 100*output/work
# Air output per total input (%)
combined = 100*output/(work+fuel)

print('Mean gross head', format(mean, '.8g'), 'm')
print('Pump electrical input', format(pump, '.8g'), 'kWh')
print('Hydro electrical output', format(hydro, '.8g'), 'kWh')
print('Stage temperature ratio', format(factor, '.8g'), '1')
print('Air heat capacity', format(thermal, '.8g'), 'kWh/K')
print('Compression electricity', format(work, '.8g'), 'kWh')
print('Stage outlet temperature', format(cold, '.8g'), 'K')
print('Air electrical output', format(output, '.8g'), 'kWh')
print('External heating duty', format(outside, '.8g'), 'kWh')
print('Heater fuel input on LHV basis', format(fuel, '.8g'), 'kWh')
print('Air output per charging electricity', format(apparent, '.8g'), '%')
print('Air output per total input', format(combined, '.8g'), '%')
