from math import log, sqrt, exp

# Minimum approach (K)
dt = 20.0
# Hot capacity rate (kW/K)
hot = 7.0
# Cold capacity rate (kW/K)
cold = 9.0
# Isothermal duty at 120 °C (kW)
extra = 200.0
# Surplus above cold target (kW)
first = hot*(60-dt)
# Just above 120 °C sink (kW)
second = first+(hot-cold)*20
# Raw cascade below latent withdrawal (kW)
third = second-extra
# End of hot stream (kW)
fourth = third+(hot-cold)*(30+dt)
# Raw cascade outlet (kW)
last = fourth-cold*(50-dt)
# Minimum hot utility (kW)
qh = -min(0,first,second,third,fourth,last)
# Minimum cold utility (kW)
qc = qh+last
# Heat recovered (kW)
recovery = 110*hot-qc
print("Raw cascade below latent withdrawal", round(third, 5), "kW")
print("Raw cascade outlet", round(last, 5), "kW")
print("Minimum hot utility", round(qh, 5), "kW")
print("Minimum cold utility", round(qc, 5), "kW")
print("Heat recovered", round(recovery, 5), "kW")
