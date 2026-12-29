from math import sqrt, log, exp

# Condensate routed to flash vessel (1)
fraction = 0.8
# Low-pressure steam demand (kg/h)
sink = 500
# Residual live steam leak (kg/h)
trap = 25
# Liquid return temperature (°C)
ret = 90
# Makeup water temperature (°C)
makeup = 15
# Boiler efficiency on LHV basis (1)
eff = 0.82
# High-pressure process steam (kg/h)
process = 5000
# Flash vapour mass fraction (1)
flash = (763-419)/2257
# Flash steam generated (kg/h)
vap = process*fraction*flash
# Flash steam used (kg/h)
credit = min(vap,sink)
# Unused flash vent (kg/h)
vent = vap-credit
# Returned liquid (kg/h)
liquid = process*fraction-vap
# Original boiler production (kg/h)
original = process+sink+200
# Revised boiler production (kg/h)
steam = process+sink-credit+trap
# Revised makeup water (kg/h)
water = steam-liquid
# Original fuel input (kW)
old = original*(2778-4.18*makeup)/(3600*eff)
# Revised fuel input (kW)
new = (steam*2778-4.18*(liquid*ret+water*makeup))/(3600*eff)
# Fuel input avoided (kW)
saving = old-new
# Makeup water avoided (kg/h)
watersave = original-water

print('Flash vapour mass fraction', format(flash, '.8g'), '1')
print('Flash steam generated', format(vap, '.8g'), 'kg/h')
print('Flash steam used', format(credit, '.8g'), 'kg/h')
print('Unused flash vent', format(vent, '.8g'), 'kg/h')
print('Returned liquid', format(liquid, '.8g'), 'kg/h')
print('Original boiler production', format(original, '.8g'), 'kg/h')
print('Revised boiler production', format(steam, '.8g'), 'kg/h')
print('Revised makeup water', format(water, '.8g'), 'kg/h')
print('Original fuel input', format(old, '.8g'), 'kW')
print('Revised fuel input', format(new, '.8g'), 'kW')
print('Fuel input avoided', format(saving, '.8g'), 'kW')
print('Makeup water avoided', format(watersave, '.8g'), 'kg/h')
