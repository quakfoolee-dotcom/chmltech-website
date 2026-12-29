from math import sqrt, log, exp

# Adjusted baseline per week (MWh)
baseline = 120
# Mean reporting use per week (MWh)
reading = 116
# Reporting weeks (weeks)
weeks = 16
# Weekly residual SD (MWh)
scatter = 6
# Lag-one residual correlation (1)
persistence = 0.8
# Persistent baseline uncertainty per week (MWh)
common = 0.5
# Persistent reporting meter uncertainty per week (MWh)
meter = 0.5
# Correlation of persistent errors (1)
correlation = 0
# Avoided energy over reporting period (MWh)
saving = (baseline-reading)*weeks
# Sum of weighted lag correlations (1)
lag = persistence*(weeks*(1-persistence)-1+persistence**weeks)/(1-persistence)**2
# Variance multiplier for the sum (1)
inflation = weeks+2*lag
# Random prediction uncertainty (MWh)
randompart = scatter*sqrt(inflation)
# Persistent uncertainty of the difference (MWh)
shared = weeks*sqrt((common-meter)**2+2*common*meter*(1-correlation))
# Combined standard uncertainty (MWh)
combined = sqrt(randompart**2+shared**2)
# Approximate 95% half-width (MWh)
width = 1.96*combined
# Lower endpoint (MWh)
lower = saving-width
# Upper endpoint (MWh)
upper = saving+width
# Equivalent independent weeks (weeks)
effective = weeks**2/inflation
# Weekly saving to clear zero (MWh)
detect = width/weeks

print('Avoided energy over reporting period', format(saving, '.8g'), 'MWh')
print('Sum of weighted lag correlations', format(lag, '.8g'), '1')
print('Variance multiplier for the sum', format(inflation, '.8g'), '1')
print('Random prediction uncertainty', format(randompart, '.8g'), 'MWh')
print('Persistent uncertainty of the difference', format(shared, '.8g'), 'MWh')
print('Combined standard uncertainty', format(combined, '.8g'), 'MWh')
print('Approximate 95% half-width', format(width, '.8g'), 'MWh')
print('Lower endpoint', format(lower, '.8g'), 'MWh')
print('Upper endpoint', format(upper, '.8g'), 'MWh')
print('Equivalent independent weeks', format(effective, '.8g'), 'weeks')
print('Weekly saving to clear zero', format(detect, '.8g'), 'MWh')
