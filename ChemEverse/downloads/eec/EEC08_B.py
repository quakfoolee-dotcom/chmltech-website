from math import sqrt, log, exp

# Fraction of leak area removed (1)
repair = 0.75
# Unloaded fraction of full power (1)
unload = 0.55
# New header gauge pressure (kPa)
pressure = 600
# Leak flow at original pressure (m³/min)
leak = 4
# Regulated process air demand (m³/min)
process = 9
# Annual operating hours (h)
hours = 6000
# Compression to grid efficiency factor (1)
eff = 0.76
# New absolute pressure ratio (1)
ratio = (pressure+100)/100
# Residual free-air leakage (m³/min)
after = leak*(1-repair)*ratio/8
# Original loaded power (kW)
full = 100*(20/60)*4*(8**0.25-1)/eff
# Revised loaded power (kW)
loaded = 100*(20/60)*4*(ratio**0.25-1)/eff
# Original loaded fraction (1)
oldfrac = (process+leak)/20
# Revised loaded fraction (1)
newfrac = (process+after)/20
# Original mean grid input (kW)
old = full*(oldfrac+(1-oldfrac)*unload)
# Revised mean grid input (kW)
new = loaded*(newfrac+(1-newfrac)*unload)
# Annual reduction (MWh)
saving = (old-new)*hours/1000
# End-use pressure margin (kPa)
gap = pressure-60-500

print('New absolute pressure ratio', format(ratio, '.8g'), '1')
print('Residual free-air leakage', format(after, '.8g'), 'm³/min')
print('Original loaded power', format(full, '.8g'), 'kW')
print('Revised loaded power', format(loaded, '.8g'), 'kW')
print('Original loaded fraction', format(oldfrac, '.8g'), '1')
print('Revised loaded fraction', format(newfrac, '.8g'), '1')
print('Original mean grid input', format(old, '.8g'), 'kW')
print('Revised mean grid input', format(new, '.8g'), 'kW')
print('Annual reduction', format(saving, '.8g'), 'MWh')
print('End-use pressure margin', format(gap, '.8g'), 'kPa')
