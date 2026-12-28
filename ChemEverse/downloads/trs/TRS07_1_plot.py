from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60.0  # Heater step (W)
B2 = 60.0  # Time (s)
B3 = 60.0  # Response time (s)
B4 = 2.568482  # Measured rise (K)
B5 = 0.04  # Residual (K)
B6 = B1 / B4  # Apparent UA (W/K)
B7 = 1 - exp(-B2 / B3)  # Response fraction (1)
B8 = B4 - B5  # Net rise (K)
B9 = B8 / B7  # Asymptote (K)
B10 = B1 / B9  # Corrected UA (W/K)
B11 = B10 * B3  # Capacity (J/K)

print('Apparent UA (W/K) = ', format(B6, ".8g"), sep="")
print('Response fraction (1) = ', format(B7, ".8g"), sep="")
print('Net rise (K) = ', format(B8, ".8g"), sep="")
print('Asymptote (K) = ', format(B9, ".8g"), sep="")
print('Corrected UA (W/K) = ', format(B10, ".8g"), sep="")
print('Capacity (J/K) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 / B4
    B7 = 1 - exp(-B2 / B3)
    B8 = B4 - B5
    B9 = B8 / B7
    B10 = B1 / B9
    B11 = B10 * B3
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Heater step (W)', 'Capacity (J/K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Heater step (W)')
ax.set_ylabel('Capacity (J/K)')
ax.set_title("TRS07 · Example 1")
ax.grid(alpha=0.2)
plt.show()
