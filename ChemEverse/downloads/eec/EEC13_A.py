from math import sqrt, log, exp

# Mild-bin supply water temperature (°C)
supply = 50
# Mild-bin pump and fan load (kW)
pumps = 5
# Mild-bin useful heat demand (kW)
load = 90
# Cold-bin useful heat demand (kW)
cold = 240
# Fraction of reversible heating COP (1)
factor = 0.42
# Cold-bin defrost time fraction (1)
defrost = 0.1
# Mild-bin fraction of two modules enabled (1)
staging = 0.5
# Mild reversible heating COP (1)
ideal = (supply+5+273.15)/(supply+5-3)
# Mild fraction of enabled capacity (1)
ratio = load/(300*staging)
# Mild operating COP (1)
mildcop = ideal*factor*(1-0.25*(1-ratio)**2)
# Mild plant electricity demand (kW)
mild = load/mildcop+pumps
# Cold running COP (1)
coldcop = factor*(55+5+273.15)/(55+5+15)
# Average cold heat-pump delivery (kW)
useful = min(cold,220*(1-defrost))
# Resistance heater duty (kW)
backup = cold-useful
# Cold plant electricity demand (kW)
winter = useful/coldcop+backup+12+30*defrost
# Seasonal electricity (MWh)
energy = (mild*3000+winter*1000)/1000
# Seasonal useful heating (MWh)
output = (load*3000+cold*1000)/1000
# Seasonal plant performance factor (1)
spf = output/energy
# Backup share of seasonal heat (%)
share = 100*(backup*1000/1000)/output

print('Mild reversible heating COP', format(ideal, '.8g'), '1')
print('Mild fraction of enabled capacity', format(ratio, '.8g'), '1')
print('Mild operating COP', format(mildcop, '.8g'), '1')
print('Mild plant electricity demand', format(mild, '.8g'), 'kW')
print('Cold running COP', format(coldcop, '.8g'), '1')
print('Average cold heat-pump delivery', format(useful, '.8g'), 'kW')
print('Resistance heater duty', format(backup, '.8g'), 'kW')
print('Cold plant electricity demand', format(winter, '.8g'), 'kW')
print('Seasonal electricity', format(energy, '.8g'), 'MWh')
print('Seasonal useful heating', format(output, '.8g'), 'MWh')
print('Seasonal plant performance factor', format(spf, '.8g'), '1')
print('Backup share of seasonal heat', format(share, '.8g'), '%')
