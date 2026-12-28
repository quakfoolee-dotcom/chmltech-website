from math import log, sqrt, exp

# Stack temperature (°C)
temp = 220
# Dry flue oxygen (%)
oxygen = 6
# Blowdown per steam (%)
blow = 8
# Feed enthalpy (kJ/kg)
hw = 260
# Steam flow (kg/s)
steam = 1.65
# Approx. air ratio (–)
excess = 21/(21-oxygen)
# Wet exhaust (kg/s)
gas = 0.1*(1+17.2*excess)
# Stack sensible loss (kW)
stack = gas*1.12*(temp-25)
# Blowdown loss (kW)
purge = steam*blow/100*(763-hw)
# Direct efficiency (%)
direct = 100*steam*(2778-hw)/5000
# Loss-based efficiency (%)
indirect = 100*(5000-stack-purge-100)/5000
# Unallocated heat (kW)
gap = (indirect-direct)*50
# Implied useful heat (kW)
fuel = steam*(2778-hw)
print("Stack sensible loss", round(stack, 5), "kW")
print("Blowdown loss", round(purge, 5), "kW")
print("Direct efficiency", round(direct, 5), "%")
print("Loss-based efficiency", round(indirect, 5), "%")
print("Unallocated heat", round(gap, 5), "kW")
