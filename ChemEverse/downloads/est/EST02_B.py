from math import sqrt, log, exp

# Discharge request (kW)
request = 200
# Service interval (h)
duration = 2
# Starting inventory (kWh)
start = 700
# Protected inventory (kWh)
reserve = 100
# Standby loss coefficient (1/h)
loss = 0.001
# Available recharge power (kW)
charge = 120
# Recharge interval (h)
time = 3
# Inventory after standby (kWh)
retained = start*exp(-6*loss)
# Requested AC energy (kWh)
offered = request*duration
# Dispatchable AC energy (kWh)
available = max(0,retained-reserve)*0.95
# AC energy supplied (kWh)
served = min(min(request,300)*duration,available)
# Unserved demand (kWh)
miss = offered-served
# Inventory after service (kWh)
low = retained-served/0.95
# AC charging accepted (kWh)
taken = min(min(charge,180)*time,(900-low)/0.9)
# Unused AC opportunity (kWh)
unused = charge*time-taken
# Final inventory (kWh)
finish = low+taken*0.9
# Inventory debt (kWh)
debt = start-finish
# Time to restore start (h)
required = (start-low)/(0.9*min(charge,180))

print('Inventory after standby', format(retained, '.8g'), 'kWh')
print('Requested AC energy', format(offered, '.8g'), 'kWh')
print('Dispatchable AC energy', format(available, '.8g'), 'kWh')
print('AC energy supplied', format(served, '.8g'), 'kWh')
print('Unserved demand', format(miss, '.8g'), 'kWh')
print('Inventory after service', format(low, '.8g'), 'kWh')
print('AC charging accepted', format(taken, '.8g'), 'kWh')
print('Unused AC opportunity', format(unused, '.8g'), 'kWh')
print('Final inventory', format(finish, '.8g'), 'kWh')
print('Inventory debt', format(debt, '.8g'), 'kWh')
print('Time to restore start', format(required, '.8g'), 'h')
