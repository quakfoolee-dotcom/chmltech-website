from math import sqrt, log, exp

# Route length (km)
length = 4
# Receiving real load (MW)
power = 3
# Resistance per phase per km (Ω/km)
res = 0.25
# Reactance per phase per km (Ω/km)
react = 0.3
# Receiving power factor lagging (1)
pf = 0.9
# Sending line voltage (kV)
voltage = 13.8
# Reactive demand (Mvar)
reactive = power*sqrt(1/pf**2-1)
# Phase resistance (Ω)
ohm = res*length
# Phase reactance (Ω)
induct = react*length
# Longitudinal product (kV²)
along = ohm*power+induct*reactive
# Quadrature product (kV²)
cross = induct*power-ohm*reactive
# Linear estimate (kV)
linear = voltage-along/voltage
# Power-flow discriminant (kV⁴)
disc = voltage**4-4*voltage**2*along-4*cross**2
# Receiving line voltage (kV)
received = sqrt((voltage**2-2*along+sqrt(disc))/2)
# Receiving current (A)
current = 1000*power/(sqrt(3)*pf*received)
# Total conductor heating (kW)
loss = 3*ohm*current**2/1000
# Voltage drop relative to source (%)
reg = 100*(1-received/voltage)
# Linear voltage bias (V)
error = 1000*(linear-received)

print('Lagging load', format(reactive, '.8g'), 'Mvar')
print('Phase resistance', format(ohm, '.8g'), 'Ω')
print('Phase reactance', format(induct, '.8g'), 'Ω')
print('Longitudinal product', format(along, '.8g'), 'kV²')
print('Quadrature product', format(cross, '.8g'), 'kV²')
print('Linear estimate', format(linear, '.8g'), 'kV')
print('Power-flow discriminant', format(disc, '.8g'), 'kV⁴')
print('Receiving line voltage', format(received, '.8g'), 'kV')
print('Receiving current', format(current, '.8g'), 'A')
print('Total conductor heating', format(loss, '.8g'), 'kW')
print('Voltage drop relative to source', format(reg, '.8g'), '%')
print('Linear voltage bias', format(error, '.8g'), 'V')
