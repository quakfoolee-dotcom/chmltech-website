from math import log, sqrt, exp

# Header meter (kg/s)
feed = 10.6
# Dryer branch (kg/s)
left = 6.0
# Heater branch (kg/s)
right = 4.0
# Header uncertainty (kg/s)
sigma = 0.3
# Common enthalpy drop (kJ/kg)
dh = 2100.0
# Mass residual (kg/s)
gap = feed-left-right
# Residual variance ((kg/s)²)
var = sigma**2+0.1**2+0.2**2
# Signed discrepancy (σ)
score = gap/sqrt(var)
# Reconciled header (kg/s)
inlet = feed-gap*sigma**2/var
# Reconciled dryer (kg/s)
dry = left+gap*0.1**2/var
# Reconciled heater (kg/s)
water = right+gap*0.2**2/var
# Delivered duty (kW)
power = (dry+water)*dh
# Raw energy gap (kW)
mismatch = gap*dh
print("Mass residual", round(gap, 5), "kg/s")
print("Signed discrepancy", round(score, 5), "σ")
print("Reconciled header", round(inlet, 5), "kg/s")
print("Reconciled dryer", round(dry, 5), "kg/s")
print("Delivered duty", round(power, 5), "kW")
