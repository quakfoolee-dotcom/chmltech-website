from math import log, sqrt, exp

# Outlet absolute pressure (kPa)
press = 150.0
# Inlet enthalpy (kJ/kg)
hin = 2400.0
# Total flow (kg/s)
flow = 2.0
# Saturated liquid (kJ/kg)
liq = (340.5418946764
    + (1.7558217682)*(press-50)
    + (-0.4331628900)*max(0,press-75)
    + (-0.2486736957)*max(0,press-100)
    + (-0.1630512927)*max(0,press-125)
    + (-0.1158932559)*max(0,press-150)
    + (-0.0869893717)*max(0,press-175)
    + (-0.0679180039)*max(0,press-200)
    + (-0.0546342038)*max(0,press-225)
    + (-0.0449892747)*max(0,press-250)
    + (-0.0377521626)*max(0,press-275))
# Saturated vapour (kJ/kg)
vap = (2645.2152220008
    + (0.6868399797)*(press-50)
    + (-0.1843817407)*max(0,press-75)
    + (-0.1050753252)*max(0,press-100)
    + (-0.0684531367)*max(0,press-125)
    + (-0.0483702650)*max(0,press-150)
    + (-0.0361091605)*max(0,press-175)
    + (-0.0280480961)*max(0,press-200)
    + (-0.0224522059)*max(0,press-225)
    + (-0.0184021756)*max(0,press-250)
    + (-0.0153724950)*max(0,press-275))
# Unclipped dome coordinate (–)
coord = (hin-liq)/(vap-liq)
# Vapour mass flow (kg/s)
mass = flow*min(1,max(0,coord))
# Liquid mass flow (kg/s)
drain = flow-mass
# Distance above saturated vapour (kJ/kg)
margin = hin-vap
print("Saturated vapour", round(vap, 5), "kJ/kg")
print("Unclipped dome coordinate", round(coord, 5), "–")
print("Vapour mass flow", round(mass, 5), "kg/s")
print("Liquid mass flow", round(drain, 5), "kg/s")
print("Distance above saturated vapour", round(margin, 5), "kJ/kg")
