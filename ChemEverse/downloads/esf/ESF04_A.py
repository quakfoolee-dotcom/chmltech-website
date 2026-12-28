from math import log, sqrt, exp

# Terminal difference (K)
approach = 30.0
# Exchanged heat (kW)
load = 600.0
# Each heat capacity rate (kW/K)
cap = 20.0
# Cold inlet (K)
cold = 300.0
# Environment (K)
env = 298.0
# Cold outlet (K)
co = cold+load/cap
# Hot inlet (K)
hi = co+approach
# Hot outlet (K)
ho = cold+approach
# Cold entropy gain (kW/K)
gain = cap*log(co/cold)
# Hot entropy change (kW/K)
change = cap*log(ho/hi)
# Entropy generation (kW/K)
gen = gain+change
# Lost work (kW)
lost = env*gen
# Required conductance (kW/K)
ua = load/approach
print("Cold entropy gain", round(gain, 5), "kW/K")
print("Hot entropy change", round(change, 5), "kW/K")
print("Entropy generation", round(gen, 5), "kW/K")
print("Lost work", round(lost, 5), "kW")
print("Required conductance", round(ua, 5), "kW/K")
