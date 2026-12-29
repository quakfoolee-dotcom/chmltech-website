from math import sqrt, log, exp

# Water mass flow (kg/s)
flow = 10
# Hydraulic diameter (m)
bore = 0.12
# One-way length (m)
length = 1500
# Insulation thickness (m)
insul = 0.04
# Plant supply (°C)
supply = 85
# User return (°C)
back = 50
# Ambient temperature (°C)
ground = 10
# Linear conductance (W/(m K))
cond = 2*3.14159265*0.04/log(1+2*insul/bore)
# Line transfer number (1)
number = cond*length/(4180*flow)
# Arrival temperature (°C)
endtemp = ground+(supply-ground)*exp(-number)
# Plant return (°C)
plantret = ground+(back-ground)*exp(-number)
# User duty (kW)
delivered = flow*4.18*(endtemp-back)
# Network heat loss (kW)
loss = flow*4.18*(supply-plantret)-delivered
# Water speed (m/s)
speed = 4*flow/(1000*3.14159265*bore**2)
# Loop pressure drop (kPa)
drop = 0.02*(2*length/bore)*speed**2/2
# Pump electricity (kW)
electric = drop*flow/(1000*0.72)
# Supply margin above 80 °C (K)
target = endtemp-80

print('Linear conductance', format(cond, '.8g'), 'W/(m K)')
print('Line transfer number', format(number, '.8g'), '1')
print('Arrival temperature', format(endtemp, '.8g'), '°C')
print('Plant return', format(plantret, '.8g'), '°C')
print('User duty', format(delivered, '.8g'), 'kW')
print('Network heat loss', format(loss, '.8g'), 'kW')
print('Water speed', format(speed, '.8g'), 'm/s')
print('Loop pressure drop', format(drop, '.8g'), 'kPa')
print('Pump electricity', format(electric, '.8g'), 'kW')
print('Supply margin above 80 °C', format(target, '.8g'), 'K')
