from math import sqrt, log, exp

# Route length (km)
length = 100
# Residual AC charging current slope (A/km)
charging = 0.05
# Delivered real power (MW)
power = 300
# Annual full-load hours (h)
hours = 5000
# Loss energy value (CAD/MWh)
price = 80
# AC minus DC route cost (MCAD/km)
saving = 0.15
# DC terminal pair premium (MCAD)
premium = 130
# AC active current (A)
active = 1000*power/(sqrt(3)*230)
# Source-end charging current (A)
reactive = charging*length
# AC sending current (A)
sending = sqrt(active**2+reactive**2)
# AC conductor loss (MW)
acline = 3*0.035*length*(active**2+reactive**2/3)/1000000
# DC pole current (A)
direct = 1000*power/400
# DC conductor loss (MW)
dcline = 2*0.035*length*direct**2/1000000
# Total AC losses (MW)
acloss = acline+0.004*power
# Total DC losses (MW)
dcloss = dcline+0.018*power
# AC minus DC total loss (MW)
delta = acloss-dcloss
# Annual loss benefit of DC (MCAD/y)
benefit = delta*hours*price/1000000
# AC minus DC capital (MCAD)
capital = saving*length-premium
# Annualized DC advantage (MCAD/y)
advantage = benefit+0.08*capital

print('AC active current', format(active, '.8g'), 'A')
print('Source-end charging current', format(reactive, '.8g'), 'A')
print('AC sending current', format(sending, '.8g'), 'A')
print('AC conductor loss', format(acline, '.8g'), 'MW')
print('DC pole current', format(direct, '.8g'), 'A')
print('DC conductor loss', format(dcline, '.8g'), 'MW')
print('Total AC losses', format(acloss, '.8g'), 'MW')
print('Total DC losses', format(dcloss, '.8g'), 'MW')
print('AC minus DC total loss', format(delta, '.8g'), 'MW')
print('Annual loss benefit of DC', format(benefit, '.8g'), 'MCAD/y')
print('AC minus DC capital', format(capital, '.8g'), 'MCAD')
print('Annualized DC advantage', format(advantage, '.8g'), 'MCAD/y')
