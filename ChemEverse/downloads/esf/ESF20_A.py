from math import log, sqrt, exp

# Process water duty (kW)
load = 1200.0
# Cooling duty (kW)
cool = 300.0
# Independent recovery (kW)
recover = 300.0
# Heating COP (–)
cop = 3.0
# Separate source limit (kW)
source = 800.0
# Import limit (kW)
limit = 1100.0
# Other loads plus chiller (kW)
base = 750+cool/3
# Residual heat (kW)
duty = load-recover
# Available pump heat (kW)
hp = min(duty,source*cop/(cop-1))
# Source extraction (kW)
draw = hp*(1-1/cop)
# HP plus resistance import (kW)
full = base+hp/cop+(duty-hp)/0.98
# Resistance-only import (kW)
electric = base+duty/0.98
# HP plus resistance overload (kW)
gap = max(0,full-limit)
# Heat under feeder cap (kW)
hybrid = min(hp,max(0,limit-base)*cop)
# Hybrid boiler fuel (kW)
fuel = (duty-hybrid)/0.8
# Original boiler fuel (kW)
gas = load/0.8
# Hybrid import (kW)
hygrid = base+hybrid/cop
# Unavoidable overload (kW)
overload = max(0,base-limit)
print("HP plus resistance import", round(full, 5), "kW")
print("Resistance-only import", round(electric, 5), "kW")
print("HP plus resistance overload", round(gap, 5), "kW")
print("Hybrid boiler fuel", round(fuel, 5), "kW")
print("Hybrid import", round(hygrid, 5), "kW")
