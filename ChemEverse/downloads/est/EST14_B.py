from math import sqrt, log, exp

# Distance to connection (km)
length = 10
# Generator output (MW)
gen = 4
# Coincident local load (MW)
demand = 1
# Inverter reactive absorption (Mvar)
absorb = 0
# Source voltage (pu)
tap = 1.01
# Phase resistance per km (Ω/km)
res = 0.35
# Phase reactance per km (Ω/km)
react = 0.3
# Net downstream load (MW)
net = demand-gen
# Total reactive demand (Mvar)
vars = 0.20+absorb
# Source line voltage (kV)
sending = 13.8*tap
# Longitudinal product (kV²)
along = length*(res*net+react*vars)
# Quadrature product (kV²)
cross = length*(react*net-res*vars)
# Linear bus voltage (pu)
simple = (sending-along/sending)/13.8
# Power-flow discriminant (kV⁴)
disc = sending**4-4*sending**2*along-4*cross**2
# Connection voltage (pu)
bus = sqrt((sending**2-2*along+sqrt(disc))/2)/13.8
# Feeder current (A)
current = 1000*sqrt(net**2+vars**2)/(sqrt(3)*13.8*bus)
# Linear voltage hosting estimate (MW)
linearcap = demand+(sending*(1.05*13.8-sending)/length+react*vars)/res
# Required inverter rating (MVA)
inverter = sqrt(gen**2+absorb**2)
# Upper voltage margin (%)
excess = 100*(1.05-bus)

print('Net downstream load', format(net, '.8g'), 'MW')
print('Total reactive demand', format(vars, '.8g'), 'Mvar')
print('Source line voltage', format(sending, '.8g'), 'kV')
print('Longitudinal product', format(along, '.8g'), 'kV²')
print('Quadrature product', format(cross, '.8g'), 'kV²')
print('Linear bus voltage', format(simple, '.8g'), 'pu')
print('Power-flow discriminant', format(disc, '.8g'), 'kV⁴')
print('Connection voltage', format(bus, '.8g'), 'pu')
print('Feeder current', format(current, '.8g'), 'A')
print('Linear voltage hosting estimate', format(linearcap, '.8g'), 'MW')
print('Required inverter rating', format(inverter, '.8g'), 'MVA')
print('Upper voltage margin', format(excess, '.8g'), '%')
