from math import sqrt, log, exp

# First-year energy conserved (MWh)
amount = 1200
# Annual fractional deterioration (1)
decay = 0.08
# Real avoided energy price (CAD/MWh)
price = 90
# Initial investment (kCAD)
capital = 550
# Annual real discount rate (1)
rate = 0.06
# Annual maintenance premium (kCAD)
maintenance = 12
# Whole years lost to delay (yr)
delay = 2
# Year-eight overhaul (kCAD)
renew = 100
# Remaining service years (yr)
years = 15-delay
# Discount to commissioning (1)
factor = 1/(1+rate)**delay
# Successive discounted energy ratio (1)
ratio = (1-decay)/(1+rate)
# Discounted energy conserved (MWh)
energy = factor*amount*(1-ratio**years)/(rate+decay)
# Maintenance present-value factor (yr)
annuity = factor*(1-1/(1+rate)**years)/rate
# Present overhaul cost (kCAD)
replacement = renew/(1+rate)**8
# Total present cost (kCAD)
cost = capital+maintenance*annuity+replacement
# Present energy benefit (kCAD)
value = price*energy/1000
# Net present value (kCAD)
npv = value-cost
# Cost of conserved energy (CAD/MWh)
cce = 1000*cost/energy
# Upfront capital margin (kCAD)
margin = 650-capital

print('Remaining service years', format(years, '.8g'), 'yr')
print('Discount to commissioning', format(factor, '.8g'), '1')
print('Successive discounted energy ratio', format(ratio, '.8g'), '1')
print('Discounted energy conserved', format(energy, '.8g'), 'MWh')
print('Maintenance present-value factor', format(annuity, '.8g'), 'yr')
print('Present overhaul cost', format(replacement, '.8g'), 'kCAD')
print('Total present cost', format(cost, '.8g'), 'kCAD')
print('Present energy benefit', format(value, '.8g'), 'kCAD')
print('Net present value', format(npv, '.8g'), 'kCAD')
print('Cost of conserved energy', format(cce, '.8g'), 'CAD/MWh')
print('Upfront capital margin', format(margin, '.8g'), 'kCAD')
