from math import sqrt, log, exp

# Charge price (CAD/MWh)
tariff = 60
# Replacement at year eight (kCAD)
replacement = 350
# Storage installed cost (kCAD)
capital = 480
# Annual AC delivery (MWh)
annual = 500
# Round-trip efficiency (1)
eff = 0.85
# Direct supply price (CAD/MWh)
direct = 85
# Annual real discount rate (1)
discount = 0.06
# Reinforcement cost (kCAD)
upgrade = 650
# Annuity factor (1)
factor = (1-(1+discount)**(-15))/discount
# Annual AC charging (MWh)
energy = annual/eff
# Storage annual outlay (kCAD)
running = 12+energy*tariff/1000
# Discounted replacement (kCAD)
future = replacement/(1+discount)**8
# Storage present cost (kCAD)
storage = capital+running*factor+future
# Discounted AC delivery (MWh)
service = annual*factor
# Levelized storage cost (CAD/MWh)
level = 1000*storage/service
# Direct energy present cost (kCAD)
directpv = annual*direct*factor/1000
# Break-even reinforcement (kCAD)
breakcost = storage-directpv
# Storage incremental value (kCAD)
benefit = upgrade-breakcost

print('Annuity factor', format(factor, '.8g'), '1')
print('Annual AC charging', format(energy, '.8g'), 'MWh')
print('Storage annual outlay', format(running, '.8g'), 'kCAD')
print('Discounted replacement', format(future, '.8g'), 'kCAD')
print('Storage present cost', format(storage, '.8g'), 'kCAD')
print('Discounted AC delivery', format(service, '.8g'), 'MWh')
print('Levelized storage cost', format(level, '.8g'), 'CAD/MWh')
print('Direct energy present cost', format(directpv, '.8g'), 'kCAD')
print('Break-even reinforcement', format(breakcost, '.8g'), 'kCAD')
print('Storage incremental value', format(benefit, '.8g'), 'kCAD')
