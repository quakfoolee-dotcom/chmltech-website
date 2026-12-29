from math import sqrt, log, exp

# Electrolyser AC consumption (kWh/kg)
elec = 52
# Net fuel-cell LHV efficiency (1)
eff = 0.55
# Hydrogen produced (kg)
mass = 100
# Compressor pressure ratio (1)
ratio = 20
# Inventory retention (1)
kept = 0.98
# Direct-use share after storage (1)
split = 0.7
# Electricity purchase price (CAD/MWh)
price = 80
# Compression electricity (kWh/kg)
compress = 4.124*300*log(ratio)/(0.65*3600)
# Total charging electricity (kWh)
charge = mass*(elec+compress)
# Hydrogen after storage (kg)
available = mass*kept
# Process hydrogen delivered (kg)
direct = available*split
# Fuel-cell hydrogen (kg)
reconvert = available-direct
# Net electricity returned (kWh)
returned = reconvert*33.33*eff
# Electric recovery from total charge (%)
ratioall = 100*returned/charge
# Electric pathway efficiency (%)
roundtrip = 100*returned/(charge*(1-split))
# Electricity expense per delivered kg (CAD/kg)
unitcost = price*charge/(1000*available)
# Electricity expense per returned MWh (CAD/MWh)
powercost = 100*price/roundtrip

print('Compression electricity', format(compress, '.8g'), 'kWh/kg')
print('Total charging electricity', format(charge, '.8g'), 'kWh')
print('Hydrogen after storage', format(available, '.8g'), 'kg')
print('Process hydrogen delivered', format(direct, '.8g'), 'kg')
print('Fuel-cell hydrogen', format(reconvert, '.8g'), 'kg')
print('Net electricity returned', format(returned, '.8g'), 'kWh')
print('Electric recovery from total charge', format(ratioall, '.8g'), '%')
print('Electric pathway efficiency', format(roundtrip, '.8g'), '%')
print('Electricity expense per delivered kg', format(unitcost, '.8g'), 'CAD/kg')
print('Electricity expense per returned MWh', format(powercost, '.8g'), 'CAD/MWh')
