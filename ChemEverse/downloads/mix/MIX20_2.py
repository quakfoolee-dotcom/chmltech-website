from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 3.1  # Proposed speed (1/s)
B2 = 0.75  # Impeller diameter (m)
B3 = 0.8  # Pilot torque (N m)
B4 = 8  # Heater duty (kW)
B5 = 2 * pi * B3 / (1000 * 5 ** 2 * 0.2 ** 5)  # Pilot power number (–)
B6 = B5 * B1 ** 3 * B2 ** 5  # Large power (kW)
B7 = 0.5 * B1 * B2 ** 3  # Circulation (m³/s)
B8 = 4 * 5 / B7  # Tracer endpoint (s)
B9 = B4 / (4 * 1000 * 0.01 * B7)  # Thermal spread (K)
B10 = max(B6 / 2, B8 / 180, B9 / 2, 1.8 / B1)  # Limiting load (–)

print('Pilot power number (–) = ', format(B5, ".8g"), sep="")
print('Large power (kW) = ', format(B6, ".8g"), sep="")
print('Circulation (m³/s) = ', format(B7, ".8g"), sep="")
print('Tracer endpoint (s) = ', format(B8, ".8g"), sep="")
print('Thermal spread (K) = ', format(B9, ".8g"), sep="")
print('Limiting load (–) = ', format(B10, ".8g"), sep="")
