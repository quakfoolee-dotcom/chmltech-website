from math import sqrt, log, exp

# Persistent extra load (kW)
waste = 10
# Main meter offset (kW)
bias = 0
# Production hours per week (h)
hours = 100
# Weekly allowance (kWh)
allow = 400
# Investigation threshold (kWh)
threshold = 1800
# Week two exceptional residual (kWh)
event = -800
# Physical excess per week (kWh)
process = waste*hours
# Apparent meter excess per week (kWh)
instrument = 168*bias
# Ordinary weekly residual (kWh)
normal = process+instrument
# Week one positive CUSUM (kWh)
first = max(0,normal-allow)
# Week two positive CUSUM (kWh)
second = max(0,first+normal+event-allow)
# Week three positive CUSUM (kWh)
third = max(0,second+normal-allow)
# Week four positive CUSUM (kWh)
fourth = max(0,third+normal-allow)
# Four-week maximum above threshold (kWh)
margin = max(max(first,second),max(third,fourth))-threshold
# Four-week signed residual (kWh)
total = 4*normal+event
# Weekly offset during idle time (kWh)
off = bias*(168-hours)

print('Physical excess per week', format(process, '.8g'), 'kWh')
print('Apparent meter excess per week', format(instrument, '.8g'), 'kWh')
print('Ordinary weekly residual', format(normal, '.8g'), 'kWh')
print('Week one positive CUSUM', format(first, '.8g'), 'kWh')
print('Week two positive CUSUM', format(second, '.8g'), 'kWh')
print('Week three positive CUSUM', format(third, '.8g'), 'kWh')
print('Week four positive CUSUM', format(fourth, '.8g'), 'kWh')
print('Four-week maximum above threshold', format(margin, '.8g'), 'kWh')
print('Four-week signed residual', format(total, '.8g'), 'kWh')
print('Weekly offset during idle time', format(off, '.8g'), 'kWh')
