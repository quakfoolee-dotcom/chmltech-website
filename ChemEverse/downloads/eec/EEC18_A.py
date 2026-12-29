from math import sqrt, log, exp

# Fraction of useful duty avoided by insulation (1)
insul = 0.25
# Recoverable fraction of remaining duty (1)
recovery = 0.4
# Heat-pump heating COP (1)
cop = 3
# Recovery pump electricity per heat transferred (1)
aux = 0.04
# Original useful duty (kW)
heat = 1200
# Electrified fraction of residual duty (1)
share = 1
# Other coincident power (kW)
other = 850
# Original boiler input (kW)
fuel = heat/0.8
# Insulation heat saving (kW)
reduce = heat*insul
# Recovery heat if installed alone (kW)
alone = heat*recovery
# Recovery heat after insulation (kW)
joint = (heat-reduce)*recovery
# Double-counted useful heat (kW)
overlap = alone-joint
# Residual heat to supply (kW)
residual = heat-reduce-joint
# Retained fuel rate (kW)
boiler = residual*(1-share)/0.8
# Heat pump plus recovery electricity (kW)
electric = residual*share/cop+joint*aux
# Independent source heat required (kW)
source = residual*share*(1-1/cop)
# Net purchased site power avoided (kW)
saving = fuel-boiler-electric
# New coincident import (kW)
grid = other+electric
# Capacity margin (kW)
margin = 1100-grid

print('Original boiler input', format(fuel, '.8g'), 'kW')
print('Insulation heat saving', format(reduce, '.8g'), 'kW')
print('Recovery heat if installed alone', format(alone, '.8g'), 'kW')
print('Recovery heat after insulation', format(joint, '.8g'), 'kW')
print('Double-counted useful heat', format(overlap, '.8g'), 'kW')
print('Residual heat to supply', format(residual, '.8g'), 'kW')
print('Retained fuel rate', format(boiler, '.8g'), 'kW')
print('Heat pump plus recovery electricity', format(electric, '.8g'), 'kW')
print('Independent source heat required', format(source, '.8g'), 'kW')
print('Net purchased site power avoided', format(saving, '.8g'), 'kW')
print('New coincident import', format(grid, '.8g'), 'kW')
print('Capacity margin', format(margin, '.8g'), 'kW')
