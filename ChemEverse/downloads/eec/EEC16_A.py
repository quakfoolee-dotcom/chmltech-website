from math import sqrt, log, exp

# Units sampled without replacement (units)
sample = 25
# SD of paired savings per unit (MWh)
spread = 12
# Anticipated saving per unit (MWh)
mean = 8
# Shared measurement standard uncertainty per unit (MWh)
common = 0.5
# Whole-site savings standard uncertainty (MWh)
site = 350
# Cost per sampled unit (CAD)
price = 300
# Anticipated annual saving (MWh)
saving = 200*mean
# Finite population multiplier (1)
factor = sqrt((200-sample)/200)
# Sampling uncertainty of total (MWh)
sampling = 200*spread*factor/sqrt(sample)
# Common uncertainty of total (MWh)
systematic = 200*common
# Isolation standard uncertainty (MWh)
combined = sqrt(sampling**2+systematic**2)
# Isolation relative half-width (%)
relative = 100*1.96*combined/saving
# Whole-site relative half-width (%)
whole = 100*1.96*site/saving
# Precision advantage of isolation (percentage points)
gap = whole-relative
# Isolation study cost (CAD)
budget = 4000+price*sample
# Isolation half-width at a census (%)
floor = 100*1.96*systematic/saving

print('Anticipated annual saving', format(saving, '.8g'), 'MWh')
print('Finite population multiplier', format(factor, '.8g'), '1')
print('Sampling uncertainty of total', format(sampling, '.8g'), 'MWh')
print('Common uncertainty of total', format(systematic, '.8g'), 'MWh')
print('Isolation standard uncertainty', format(combined, '.8g'), 'MWh')
print('Isolation relative half-width', format(relative, '.8g'), '%')
print('Whole-site relative half-width', format(whole, '.8g'), '%')
print('Precision advantage of isolation', format(gap, '.8g'), 'percentage points')
print('Isolation study cost', format(budget, '.8g'), 'CAD')
print('Isolation half-width at a census', format(floor, '.8g'), '%')
