from math import sqrt, log, exp

# Peak excess over import limit (kW)
peak = 150
# Length of each peak (h)
width = 2
# Recharge gap (h)
gap = 0
# Usable off-peak charging power (kW)
spare = 100
# One-way efficiency (1)
eta = 0.95
# Usable fraction of nameplate (1)
window = 0.8
# AC energy per peak (kWh)
pulse = peak*width
# Inventory per peak (kWh)
withdraw = pulse/eta
# Gap refill (kWh)
restore = min(withdraw,spare*gap*eta)
# Maximum inventory draw (kWh)
swing = 2*withdraw-restore
# Nominal energy needed (kWh)
rating = swing/window
# Full refill time per peak (h)
hours = withdraw/(spare*eta)
# Time available after peaks (h)
tail = 24-2*width-gap
# End-of-day refill margin (kWh)
margin = tail*spare*eta-swing

print('AC energy per peak', format(pulse, '.8g'), 'kWh')
print('Inventory per peak', format(withdraw, '.8g'), 'kWh')
print('Gap refill', format(restore, '.8g'), 'kWh')
print('Maximum inventory draw', format(swing, '.8g'), 'kWh')
print('Nominal energy needed', format(rating, '.8g'), 'kWh')
print('Full refill time per peak', format(hours, '.8g'), 'h')
print('Time available after peaks', format(tail, '.8g'), 'h')
print('End-of-day refill margin', format(margin, '.8g'), 'kWh')
