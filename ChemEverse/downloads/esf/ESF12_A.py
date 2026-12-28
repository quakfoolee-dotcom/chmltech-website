from math import log, sqrt, exp

# Evaporating temperature (°C)
evap = -5.0
# Condensing temperature (°C)
cond = 40.0
# Superheat above nominal evaporation (K)
sh = 5.0
# Suction pressure loss (%)
dp = 2.0
# Isentropic efficiency (%)
eff = 75.0
# Useful cooling (kW)
cool = 100.0
# Evaporator offset (K)
u = evap+5
# Condenser offset (K)
v = cond-40
# Superheat offset (K)
w = sh-5
# Loss offset (points)
y = dp-2
# Suction enthalpy (kJ/kg)
suction = ((400.155770854831)
    + (0.618641138237)*u
    + (0.868025714345)*w
    + (0.067337745572)*y
    + (-0.000831667689)*u*u
    + (0.003882161805)*u*w
    + (0.002095572765)*u*y
    + (-0.000263938729)*w*w
    + (-0.001218888214)*w*y
    + (-0.000105476341)*y*y
    + (-0.000007206229)*u*u*u
    + (0.000018205421)*u*u*w
    + (0.000024882361)*u*u*y
    + (-0.000025816368)*u*w*w
    + (-0.000034451109)*u*w*y
    + (-0.000004910847)*u*y*y
    + (0.000018172977)*w*w*w
    + (0.000022884036)*w*w*y
    + (0.000005567832)*w*y*y
    + (0.000000345522)*y*y*y)
# Ideal enthalpy rise (kJ/kg)
rise = ((31.090388688480)
    + (-0.812430104989)*u
    + (0.584437954807)*v
    + (0.160946299267)*w
    + (0.262753336073)*y
    + (0.003454475743)*u*u
    + (-0.000647696367)*u*v
    + (-0.003633553744)*u*w
    + (-0.000588911528)*u*y
    + (-0.002050928174)*v*v
    + (0.003398011760)*v*w
    + (0.001094684855)*v*y
    + (-0.000415442015)*w*w
    + (0.000757959177)*w*y
    + (0.001522418068)*y*y
    + (-0.000015247490)*u*u*u
    + (0.000008002590)*u*u*v
    + (0.000007788951)*u*u*w
    + (-0.000005663801)*u*u*y
    + (0.000000149939)*u*v*v
    + (0.000003681687)*u*v*w
    + (0.000005868294)*u*v*y
    + (0.000002906303)*u*w*w
    + (0.000003933740)*u*w*y
    + (0.000000737914)*u*y*y
    + (0.000002812005)*v*v*v
    + (-0.000000846699)*v*v*w
    + (-0.000000272801)*v*v*y
    + (-0.000010093353)*v*w*w
    + (-0.000006739401)*v*w*y
    + (0.000003853474)*v*y*y
    + (0.000005095213)*w*w*w
    + (0.000003428675)*w*w*y
    + (0.000004401946)*w*y*y
    + (0.000011198785)*y*y*y)
# Condenser liquid (kJ/kg)
liq = (251.941729161420)+(1.476249219625)*v+(0.002423525700)*v*v+(0.000017195714)*v*v*v
# Refrigerant flow (kg/s)
flow = cool/(suction-liq)
# Compressor power (kW)
power = flow*rise*100/eff
# Cooling COP (–)
cop = cool/power
# Condenser duty (kW)
reject = cool+power
# Reversible COP (–)
limit = (evap+273.15)/(cond-evap)
print("Refrigerant flow", round(flow, 5), "kg/s")
print("Compressor power", round(power, 5), "kW")
print("Cooling COP", round(cop, 5), "–")
print("Condenser duty", round(reject, 5), "kW")
print("Reversible COP", round(limit, 5), "–")
