from math import sqrt, log, exp

# Total cooled face area (m²)
area = 100
# Phase-to-coolant approach (K)
delta = 20
# Required thermal power (kW)
duty = 40
# Phase-change material volume (m³)
volume = 4
# Solid conductivity (W/(m K))
conduct = 0.4
# Coolant film coefficient (W/(m² K))
film = 500
# Latent heat (kJ/kg)
latent = 180
# Available freezing depth (m)
length = volume/area
# Initial latent inventory (kWh)
energy = 900*volume*latent/3600
# Initial heat transfer (kW)
initial = film*area*delta/1000
# Allowable total resistance (m² K/W)
resist = area*delta/(1000*duty)
# Front at service cutoff (m)
depth = min(length,max(0,conduct*(resist-1/film)))
# Frozen fraction at cutoff (1)
fraction = depth/length
# Heat released while qualified (kWh)
useful = energy*fraction
# Residual latent inventory (kWh)
left = energy-useful
# Unthrottled service time (h)
clock = 900*latent*(depth/film+depth**2/(2*conduct))/(3.6*delta)
# Ideal controlled service (h)
regulated = useful/duty

print('Available freezing depth', format(length, '.8g'), 'm')
print('Initial latent inventory', format(energy, '.8g'), 'kWh')
print('Initial heat transfer', format(initial, '.8g'), 'kW')
print('Allowable total resistance', format(resist, '.8g'), 'm² K/W')
print('Front at service cutoff', format(depth, '.8g'), 'm')
print('Frozen fraction at cutoff', format(fraction, '.8g'), '1')
print('Heat released while qualified', format(useful, '.8g'), 'kWh')
print('Residual latent inventory', format(left, '.8g'), 'kWh')
print('Unthrottled service time', format(clock, '.8g'), 'h')
print('Ideal controlled service', format(regulated, '.8g'), 'h')
