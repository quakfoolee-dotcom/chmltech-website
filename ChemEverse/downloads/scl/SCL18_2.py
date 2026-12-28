from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.038  # Channel miss given intact supply (–)
B2 = 0.0145  # Common outage probability (–)
B3 = 7.5  # Demands per year (1/y)
B4 = 6.75  # Observation period (y)
B5 = B1 ** 2  # Independent pair unavailability (–)
B6 = (1 - B2) * B5  # Independent contribution (–)
B7 = B2 + B6  # Both indications lost (–)
B8 = 100 * B2 / B7  # Common outage share (%)
B9 = B3 * B4  # Expected demands (–)
B10 = B9 * B7  # Expected joint losses (events)

print('Independent pair unavailability (–) = ', format(B5, ".8g"), sep="")
print('Independent contribution (–) = ', format(B6, ".8g"), sep="")
print('Both indications lost (–) = ', format(B7, ".8g"), sep="")
print('Common outage share (%) = ', format(B8, ".8g"), sep="")
print('Expected demands (–) = ', format(B9, ".8g"), sep="")
print('Expected joint losses (events) = ', format(B10, ".8g"), sep="")
