from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 50.0  # Strain rate (1/s)
B2 = 1000.0  # Diffusivity (µm²/s)
B3 = 300.0  # Initial thickness (µm)
B4 = 110.0  # Exposure (ms)
B5 = sqrt(B2 / B1)  # Diffusion scale (µm)
B6 = B1 * B3 ** 2 / B2  # Initial Péclet number (–)
B7 = B1 * B4 / 1000  # Accumulated strain (–)
B8 = B3 * exp(-B7)  # Advective width (µm)
B9 = 1000 * log(B3 / B5) / B1  # Crossover time (ms)
B10 = B4 / B9  # Exposure ratio (–)

print('Diffusion scale (µm) = ', format(B5, ".8g"), sep="")
print('Initial Péclet number (–) = ', format(B6, ".8g"), sep="")
print('Accumulated strain (–) = ', format(B7, ".8g"), sep="")
print('Advective width (µm) = ', format(B8, ".8g"), sep="")
print('Crossover time (ms) = ', format(B9, ".8g"), sep="")
print('Exposure ratio (–) = ', format(B10, ".8g"), sep="")
