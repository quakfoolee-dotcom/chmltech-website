from math import log, sqrt, exp

# Excess dry air (%)
air = 15.0
# Feed moisture (kg/kg CH₄)
water = 0.5
# Exhaust water condensed (%)
cond = 0.0
# Dry methane (kg/h)
fuel = 80.0
# Oxygen supplied (kmol/kmol)
oxy = 2*(1+air/100)
# Nitrogen supplied (kmol/kmol)
nit = 3.76*oxy
# Product water (kg/kg CH₄)
wet = 2*18/16+water
# Dry oxygen (%)
dryo = 100*(oxy-2)/(1+nit+oxy-2)
# Higher heating value (MJ/kg CH₄)
hhv = 50+2.25*2.44
# Heat release per wet feed (MJ/kg wet)
net = (hhv-wet*(1-cond/100)*2.44)/(1+water)
# Heat release (kW)
release = net*fuel*(1+water)/3.6
# Wet flue flow before condensation (kg/h)
flue = fuel*(1+water+(oxy*32+nit*28)/16)
print("Product water", round(wet, 5), "kg/kg CH₄")
print("Dry oxygen", round(dryo, 5), "%")
print("Heat release per wet feed", round(net, 5), "MJ/kg wet")
print("Heat release", round(release, 5), "kW")
print("Wet flue flow before condensation", round(flue, 5), "kg/h")
