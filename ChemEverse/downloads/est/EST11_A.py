from math import sqrt, log, exp

# Three-phase real load (kW)
power = 850
# Lagging power factor (1)
pf = 0.95
# Secondary line voltage (V)
voltage = 600
# Transformer nameplate (kVA)
rating = 1000
# No-load loss (kW)
core = 2
# Rated-current winding loss (kW)
copper = 11
# Apparent demand (kVA)
apparent = power/pf
# Inductive reactive demand (kvar)
reactive = power*sqrt(1/pf**2-1)
# Secondary RMS current (A)
current = 1000*apparent/(sqrt(3)*voltage)
# Rated current at 600 V (A)
rated = 1000*rating/(sqrt(3)*600)
# Current loading (%)
loading = 100*current/rated
# Nameplate margin (kVA)
room = rating-apparent
# Real-power margin at fixed power factor (kW)
realroom = pf*(min(rating,rating*voltage/600)-apparent)
# Winding loss (kW)
winding = copper*(current/rated)**2
# Upstream real input (kW)
supply = power+core+winding
# Transformer efficiency (%)
yieldratio = 100*power/supply

print('Apparent demand', format(apparent, '.8g'), 'kVA')
print('Inductive reactive demand', format(reactive, '.8g'), 'kvar')
print('Secondary RMS current', format(current, '.8g'), 'A')
print('Rated current at 600 V', format(rated, '.8g'), 'A')
print('Current loading', format(loading, '.8g'), '%')
print('Nameplate margin', format(room, '.8g'), 'kVA')
print('Real-power margin at fixed power factor', format(realroom, '.8g'), 'kW')
print('Winding loss', format(winding, '.8g'), 'kW')
print('Upstream real input', format(supply, '.8g'), 'kW')
print('Transformer efficiency', format(yieldratio, '.8g'), '%')
