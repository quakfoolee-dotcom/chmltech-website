from math import sqrt, log, exp

# Common support outage (h)
shared = 2
# Essential demand (kW)
demand = 450
# Train repair window (h)
repair = 6
# Net power per train (kW)
train = 500
# Independent bridge power (kW)
bridge = 100
# Surviving train AC budget (kWh)
stock = 3000
# Healthy power margin (kW)
normal = 2*train-demand
# Single-train power margin (kW)
residual = train-demand
# Survivor operating time (h)
window = repair-shared
# Bridge delivery (kWh)
bridgeuse = bridge*shared
# Common outage shortfall (kWh)
common = (demand-bridge)*shared
# Survivor delivery (kWh)
served = min(stock,min(train,demand)*window)
# Later shortfall (kWh)
later = window*demand-served
# Unserved energy (kWh)
unmet = common+later
# Total service requested (kWh)
exposure = repair*demand
# Demand served (%)
fraction = 100*(bridgeuse+served)/exposure

print('Healthy power margin', format(normal, '.8g'), 'kW')
print('Single-train power margin', format(residual, '.8g'), 'kW')
print('Survivor operating time', format(window, '.8g'), 'h')
print('Bridge delivery', format(bridgeuse, '.8g'), 'kWh')
print('Common outage shortfall', format(common, '.8g'), 'kWh')
print('Survivor delivery', format(served, '.8g'), 'kWh')
print('Later shortfall', format(later, '.8g'), 'kWh')
print('Unserved energy', format(unmet, '.8g'), 'kWh')
print('Total service requested', format(exposure, '.8g'), 'kWh')
print('Demand served', format(fraction, '.8g'), '%')
