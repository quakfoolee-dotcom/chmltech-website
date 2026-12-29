from math import sqrt, log, exp

# Reporting electricity (MWh)
electric = 5200
# Reporting gas on LHV basis (GJ)
gas = 32000
# Reporting output (t)
tonnes = 36000
# Reporting heating degree days (K d)
weather = 2400
# Additional intensive product (t)
mix = 1000
# Omitted project electricity (MWh)
aux = 120
# Standard uncertainty of net savings (MWh)
uncert = 320
# Expected electricity (MWh)
ebase = 6500+0.1*(tonnes-40000)+0.04*mix
# Expected gas (GJ)
gbase = 42000+0.6*(tonnes-40000)+4*(weather-3000)+0.12*mix
# Adjusted purchased energy (MWh)
basis = ebase+gbase/3.6
# Reconciled use (MWh)
used = electric+aux+gas/3.6
# Adjusted energy saved (MWh)
saved = basis-used
# Point saving (%)
fraction = 100*saved/basis
# Lower endpoint (MWh)
lower = saved-1.96*uncert
# Evidence beyond the 20% target (MWh)
margin = lower-0.20*basis
# Annual variable bill avoided (kCAD)
bill = 0.1*(ebase-electric-aux)+0.012*(gbase-gas)

print('Expected electricity', format(ebase, '.8g'), 'MWh')
print('Expected gas', format(gbase, '.8g'), 'GJ')
print('Adjusted purchased energy', format(basis, '.8g'), 'MWh')
print('Reconciled use', format(used, '.8g'), 'MWh')
print('Adjusted energy saved', format(saved, '.8g'), 'MWh')
print('Point saving', format(fraction, '.8g'), '%')
print('Lower endpoint', format(lower, '.8g'), 'MWh')
print('Evidence beyond the 20% target', format(margin, '.8g'), 'MWh')
print('Annual variable bill avoided', format(bill, '.8g'), 'kCAD')
