from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 300.0  # Elapsed (s)
B2 = 3.5  # Balanced power (kW)
B3 = 0.08  # Log slope (1/K)
B4 = 0.5  # Conductance (kW/K)
B5 = 100.0  # Capacity (kJ/K)
B6 = 0.2  # Initial perturbation (K)
B7 = B2 * B3  # Source slope (kW/K)
B8 = B4 - B7  # Restoring slope (kW/K)
B9 = -B8 / B5  # Growth (1/s)
B10 = B9 * B1  # Exponent (1)
B11 = exp(B10)  # Fraction remaining (1)
B12 = B6 * B11  # Final perturbation (K)

print('Source slope (kW/K) = ', format(B7, ".8g"), sep="")
print('Restoring slope (kW/K) = ', format(B8, ".8g"), sep="")
print('Growth (1/s) = ', format(B9, ".8g"), sep="")
print('Exponent (1) = ', format(B10, ".8g"), sep="")
print('Fraction remaining (1) = ', format(B11, ".8g"), sep="")
print('Final perturbation (K) = ', format(B12, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B7 = B2 * B3
    B8 = B4 - B7
    B9 = -B8 / B5
    B10 = B9 * B1
    B11 = exp(B10)
    B12 = B6 * B11
    return B12
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Elapsed (s)', 'Final perturbation (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Elapsed (s)')
ax.set_ylabel('Final perturbation (K)')
ax.set_title("TRS04 · Example 2")
ax.grid(alpha=0.2)
plt.show()
