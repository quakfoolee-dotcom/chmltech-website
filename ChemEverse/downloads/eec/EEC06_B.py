from math import sqrt, log, exp

# New motor shaft rating (kW)
rating = 100
# Low-duty shaft load (kW)
shaft = 15
# Low-duty fraction of running hours (1)
share = 0.8
# Running hours per year (h)
hours = 6000
# Running drive efficiency (1)
drive = 0.96
# New stopped controls draw (kW)
standby = 0.5
# Old input at low duty (kW)
low = shaft+1.8+0.00048*shaft**2
# Old input at high duty (kW)
high = 45+1.8+0.00048*45**2
# Original annual electricity (MWh)
old = hours*(share*low+(1-share)*high)/1000
# New constant motor loss (kW)
fixed = 0.016*rating
# New low-duty motor input (kW)
motor = shaft+fixed+0.024*shaft**2/rating
# New low-duty motor efficiency (1)
eff = shaft/motor
# New low-duty grid input (kW)
newlow = motor/drive
# New high-duty grid input (kW)
newhigh = (45+fixed+0.024*45**2/rating)/drive
# Stopped annual electricity (MWh)
idle = (8760-hours)*standby/1000
# New annual electricity (MWh)
annual = hours*(share*newlow+(1-share)*newhigh)/1000+idle
# Annual net reduction (MWh)
saving = old-annual

print('Old input at low duty', format(low, '.8g'), 'kW')
print('Old input at high duty', format(high, '.8g'), 'kW')
print('Original annual electricity', format(old, '.8g'), 'MWh')
print('New constant motor loss', format(fixed, '.8g'), 'kW')
print('New low-duty motor input', format(motor, '.8g'), 'kW')
print('New low-duty motor efficiency', format(eff, '.8g'), '1')
print('New low-duty grid input', format(newlow, '.8g'), 'kW')
print('New high-duty grid input', format(newhigh, '.8g'), 'kW')
print('Stopped annual electricity', format(idle, '.8g'), 'MWh')
print('New annual electricity', format(annual, '.8g'), 'MWh')
print('Annual net reduction', format(saving, '.8g'), 'MWh')
