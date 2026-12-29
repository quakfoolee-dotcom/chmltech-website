from math import sqrt, log, exp

# Static head (m)
lift = 30
# Required water flow (L/s)
flow = 48
# Trial speed ratio (1)
speed = 0.8
# Motor efficiency (1)
motor = 0.92
# Drive efficiency (1)
drive = 0.97
# Annual service hours (h)
hours = 6000
# Target fraction of design flow (1)
frac = flow/60
# Unthrottled system head at target (m)
system = lift+(40-lift)*frac**2
# Full-speed pump head at target (m)
head = 60-20*frac**2
# Head dissipated in throttle (m)
valve = head-system
# Required open-valve speed ratio (1)
need = sqrt((system+20*frac**2)/60)
# Flow at trial speed (L/s)
trial = 60*sqrt(max(0,60*speed**2-lift)/(60-lift))
# Trial flow margin (L/s)
margin = trial-flow
# Pump efficiency under throttling (1)
baseeff = 0.8-0.5*(frac-1)**2
# Pump efficiency at matched speed (1)
neweff = 0.8-0.5*(frac/need-1)**2
# Throttled electrical input (kW)
old = 9.81*flow*head/(1000*baseeff*motor)
# Matched-speed electrical input (kW)
power = 9.81*flow*system/(1000*neweff*motor*drive)
# Annual reduction at matched service (MWh)
saving = (old-power)*hours/1000

print('Target fraction of design flow', format(frac, '.8g'), '1')
print('Unthrottled system head at target', format(system, '.8g'), 'm')
print('Full-speed pump head at target', format(head, '.8g'), 'm')
print('Head dissipated in throttle', format(valve, '.8g'), 'm')
print('Required open-valve speed ratio', format(need, '.8g'), '1')
print('Flow at trial speed', format(trial, '.8g'), 'L/s')
print('Trial flow margin', format(margin, '.8g'), 'L/s')
print('Pump efficiency under throttling', format(baseeff, '.8g'), '1')
print('Pump efficiency at matched speed', format(neweff, '.8g'), '1')
print('Throttled electrical input', format(old, '.8g'), 'kW')
print('Matched-speed electrical input', format(power, '.8g'), 'kW')
print('Annual reduction at matched service', format(saving, '.8g'), 'MWh')
