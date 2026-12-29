from math import sqrt, log, exp

# Plant real demand (kW)
demand = 1200
# Fraction of battery power at plant (1)
share = 0
# Total AC discharge (kW)
power = 150
# Branch apparent power limit (kVA)
rating = 1100
# Plant reactive demand (kvar)
reactive = 0
# Per-phase resistance (Ω)
resist = 0
# Per-phase reactance (Ω)
react = 0
# Plant-side injection (kW)
localp = share*power
# Receiving real power (kW)
branch = demand-localp
# Receiving apparent power (kVA)
apparent = sqrt(branch**2+reactive**2)
# Nominal-voltage line current (A)
amps = apparent/(sqrt(3)*4.16)
# Estimated conductor loss (kW)
loss = 3*amps**2*resist/1000
# Grid real import (kW)
grid = demand-power+loss
# Estimated plant voltage (kV)
volt = 4.16-(resist*branch+react*reactive)/(1000*4.16)
# Branch loading (%)
util = 100*apparent/rating
# Branch headroom (kVA)
margin = rating-apparent

print('Plant-side injection', format(localp, '.8g'), 'kW')
print('Receiving real power', format(branch, '.8g'), 'kW')
print('Receiving apparent power', format(apparent, '.8g'), 'kVA')
print('Nominal-voltage line current', format(amps, '.8g'), 'A')
print('Estimated conductor loss', format(loss, '.8g'), 'kW')
print('Grid real import', format(grid, '.8g'), 'kW')
print('Estimated plant voltage', format(volt, '.8g'), 'kV')
print('Branch loading', format(util, '.8g'), '%')
print('Branch headroom', format(margin, '.8g'), 'kVA')
