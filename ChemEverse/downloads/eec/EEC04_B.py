from math import sqrt, log, exp

# Candidate heating balance point (°C)
breakpoint = 12
# Reporting day mean temperature (°C)
outdoor = 10
# Reporting day output (t)
outputmass = 50
# Cold calibration day use (MWh)
cold = 32
# Reporting day reading (MWh)
observed = 23
# Production coefficient (MWh/t)
slope = (28-20)/(80-40)
# Daily intercept (MWh)
fixed = 20-40*slope
# Heat response per degree-day (MWh/(K d))
weather = (cold-fixed-40*slope)/(breakpoint-4)
# Predicted validation consumption (MWh)
check = fixed+60*slope+weather*max(0,breakpoint-12)
# Validation residual (MWh)
error = 28-check
# Reporting heating exposure (K d)
exposure = max(0,breakpoint-outdoor)
# Adjusted reporting baseline (MWh)
baseline = fixed+slope*outputmass+weather*exposure
# Apparent avoided energy (MWh)
saving = baseline-observed
# Temperature outside training range (K)
outside = max(0,max(4-outdoor,outdoor-20))
# Output outside training range (t)
excess = max(0,max(40-outputmass,outputmass-80))

print('Production coefficient', format(slope, '.8g'), 'MWh/t')
print('Daily intercept', format(fixed, '.8g'), 'MWh')
print('Heat response per degree-day', format(weather, '.8g'), 'MWh/(K d)')
print('Predicted validation consumption', format(check, '.8g'), 'MWh')
print('Validation residual', format(error, '.8g'), 'MWh')
print('Reporting heating exposure', format(exposure, '.8g'), 'K d')
print('Adjusted reporting baseline', format(baseline, '.8g'), 'MWh')
print('Apparent avoided energy', format(saving, '.8g'), 'MWh')
print('Temperature outside training range', format(outside, '.8g'), 'K')
print('Output outside training range', format(excess, '.8g'), 't')
