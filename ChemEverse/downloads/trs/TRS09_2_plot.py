from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 360.0  # Release (J)
B2 = 0.1  # Decay constant (1/min)
B3 = 12.0  # Sample capacity (J/K)
B4 = 6.0  # Cell capacity (J/K)
B5 = 0.5  # Threshold (K/min)
B6 = B1 * B2  # Initial rate (J/min)
B7 = B3 + B4  # Total capacity (J/K)
B8 = B6 / B7  # Initial slope (K/min)
B9 = B8 / B5  # Signal ratio (1)
B10 = log(B9) / B2  # Crossing time (min)
B11 = 1 - exp(-B2 * B10)  # Released fraction (1)

print('Initial rate (J/min) = ', format(B6, ".8g"), sep="")
print('Total capacity (J/K) = ', format(B7, ".8g"), sep="")
print('Initial slope (K/min) = ', format(B8, ".8g"), sep="")
print('Signal ratio (1) = ', format(B9, ".8g"), sep="")
print('Crossing time (min) = ', format(B10, ".8g"), sep="")
print('Released fraction (1) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 * B2
    B7 = B3 + B4
    B8 = B6 / B7
    B9 = B8 / B5
    B10 = log(B9) / B2
    B11 = 1 - exp(-B2 * B10)
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Release (J)', 'Released fraction (1)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Release (J)')
ax.set_ylabel('Released fraction (1)')
ax.set_title("TRS09 · Example 2")
ax.grid(alpha=0.2)
plt.show()
