from math import log, sqrt, exp

# Error correlation (–)
corr = 0.4
# Useful heat (kW)
heat = 1200.0
# Heat uncertainty (%)
sigma = 3.0
# Expected COP (–)
cop = 3.0
# COP uncertainty (%)
spread = 5.0
# Estimated input (kW)
power = heat/cop
# Relative variance (–)
var = (sigma**2+spread**2-2*corr*sigma*spread)/10000
# Standard uncertainty (kW)
std = power*sqrt(var)
# Predictive deviation (kW)
pred = sqrt(std**2+12**2)
# Lower 95% limit (kW)
low = power-1.96*pred
# Upper 95% limit (kW)
high = power+1.96*pred
# Residual for 440 kW reading (σ)
z = (440-power)/pred
print("Standard uncertainty", round(std, 5), "kW")
print("Predictive deviation", round(pred, 5), "kW")
print("Lower 95% limit", round(low, 5), "kW")
print("Upper 95% limit", round(high, 5), "kW")
print("Residual for 440 kW reading", round(z, 5), "σ")
