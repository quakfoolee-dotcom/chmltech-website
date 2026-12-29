from math import sqrt, log, exp

# Liquid per half-circuit (m³)
volume = 20
# Total active cell area (m²)
area = 200
# Active species concentration (mol/L)
conc = 1.5
# Accessible redox fraction (1)
swing = 0.8
# Allowable current density (A/m²)
density = 800
# Pump power at the bus (kW)
pump = 8
# Peak load (kW)
pulse = 250
# Accessible electron amount (mol)
moles = 1000*volume*conc*swing
# Stack-side energy (kWh)
capacity = moles*96485*1.25/3600000
# Stack power limit (kW)
gross = density*area*1.25/1000
# Maximum net AC output (kW)
net = gross*0.96-pump
# Duration at stack limit (h)
full = capacity/gross
# Duration at 100 kW net (h)
steady = capacity*0.96/(100+pump)
# Secondary peak power (kW)
assist = max(0,pulse-net)
# Secondary AC pulse energy (kWh)
burst = assist*5/60
# Secondary nominal energy floor (kWh)
size = burst/(0.8*0.95)
# Extra active area for peak (m²)
areaadd = max(0,(pulse+pump)*1000/(0.96*density*1.25)-area)

print('Accessible electron amount', format(moles, '.8g'), 'mol')
print('Stack-side energy', format(capacity, '.8g'), 'kWh')
print('Stack power limit', format(gross, '.8g'), 'kW')
print('Maximum net AC output', format(net, '.8g'), 'kW')
print('Duration at stack limit', format(full, '.8g'), 'h')
print('Duration at 100 kW net', format(steady, '.8g'), 'h')
print('Secondary peak power', format(assist, '.8g'), 'kW')
print('Secondary AC pulse energy', format(burst, '.8g'), 'kWh')
print('Secondary nominal energy floor', format(size, '.8g'), 'kWh')
print('Extra active area for peak', format(areaadd, '.8g'), 'm²')
