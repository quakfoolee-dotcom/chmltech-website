from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 20.0  # Elapsed (s)
B2 = 4.0  # Initial contrast (K)
B3 = 1.0  # Later contrast (K)
B4 = 100.0  # Capacity (kJ/K)
B5 = 0.2  # Local share (1)
B6 = log(B2 / B3)  # Log decrement (1)
B7 = B1 / B6  # Exchange time (s)
B8 = B4 * B5  # Local capacity (kJ/K)
B9 = B8 * (1 - B5)  # Reduced capacity (kJ/K)
B10 = B9 / B7  # Exchange (kW/K)
B11 = B10 * B2  # Initial transfer (kW)

print('Log decrement (1) = ', format(B6, ".8g"), sep="")
print('Exchange time (s) = ', format(B7, ".8g"), sep="")
print('Local capacity (kJ/K) = ', format(B8, ".8g"), sep="")
print('Reduced capacity (kJ/K) = ', format(B9, ".8g"), sep="")
print('Exchange (kW/K) = ', format(B10, ".8g"), sep="")
print('Initial transfer (kW) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = log(B2 / B3)
    B7 = B1 / B6
    B8 = B4 * B5
    B9 = B8 * (1 - B5)
    B10 = B9 / B7
    B11 = B10 * B2
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Elapsed (s)', 'Initial transfer (kW)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Elapsed (s)')
ax.set_ylabel('Initial transfer (kW)')
ax.set_title("TRS14 · Example 2")
ax.grid(alpha=0.2)
plt.show()
