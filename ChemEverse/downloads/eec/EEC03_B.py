from math import sqrt, log, exp

# Total good production (t)
tonnes = 1500
# Mass fraction of grade B (1)
mix = 0.25
# Fixed running overhead (MWh)
fixed = 120
# Additional idle hours (h)
idle = 100
# Variable energy penalty (%)
loss = 10
# Fraction rejected before shipment (1)
reject = 0
# Additional idle consumption (MWh)
hours = 0.2*idle
# Reference energy per processed tonne (MWh/t)
unit = 0.3*(1-mix)+0.7*mix
# Total processed mass (t)
feed = tonnes/(1-reject)
# Expected energy at observed mix and good output (MWh)
reference = fixed+hours+tonnes*unit
# Measured variable energy in teaching case (MWh)
variable = feed*unit*(1+loss/100)
# Total metered energy (MWh)
actual = fixed+hours+variable
# Raw specific energy (kWh/t)
intensity = 1000*actual/tonnes
# Excess over adjusted reference (MWh)
variance = actual-reference
# Adjusted energy index (%)
index = 100*actual/reference
# Equivalent grade A output (t)
standard = tonnes*unit/0.3

print('Additional idle consumption', format(hours, '.8g'), 'MWh')
print('Reference energy per processed tonne', format(unit, '.8g'), 'MWh/t')
print('Total processed mass', format(feed, '.8g'), 't')
print('Expected energy at observed mix and good output', format(reference, '.8g'), 'MWh')
print('Measured variable energy in teaching case', format(variable, '.8g'), 'MWh')
print('Total metered energy', format(actual, '.8g'), 'MWh')
print('Raw specific energy', format(intensity, '.8g'), 'kWh/t')
print('Excess over adjusted reference', format(variance, '.8g'), 'MWh')
print('Adjusted energy index', format(index, '.8g'), '%')
print('Equivalent grade A output', format(standard, '.8g'), 't')
