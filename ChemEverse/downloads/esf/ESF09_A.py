from math import log, sqrt, exp

# Pressure ratio (–)
pr = 12.0
# Turbine inlet (K)
hot = 1400.0
# Compressor inlet (K)
air = 300.0
# Compressor efficiency (%)
ec = 84.0
# Turbine efficiency (%)
et = 88.0
# Isentropic temperature ratio (–)
r = pr**(2/7)
# Compressor outlet (K)
tout = air*(1+(r-1)*100/ec)
# Exhaust temperature (K)
exhaust = hot*(1-et/100*(1-1/r))
# Compression (kJ/kg)
compression = 1.005*(tout-air)
# Turbine work (kJ/kg)
gross = 1.005*(hot-exhaust)
# Net work (kJ/kg)
net = gross-compression
# Heat input (kJ/kg)
input = 1.005*(hot-tout)
# Thermal efficiency (%)
eff = 100*net/input
# Peak work pressure ratio (–)
opt = (hot*ec*et/(air*10000))**1.75
print("Compression", round(compression, 5), "kJ/kg")
print("Turbine work", round(gross, 5), "kJ/kg")
print("Net work", round(net, 5), "kJ/kg")
print("Thermal efficiency", round(eff, 5), "%")
print("Peak work pressure ratio", round(opt, 5), "–")
