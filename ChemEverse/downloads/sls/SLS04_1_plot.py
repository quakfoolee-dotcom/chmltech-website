from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 240  # Initial count (millions/L)
B2 = 40  # Final count (millions/L)
B3 = 10  # Time (min)
B4 = 12  # Gradient (1/s)
B5 = 0.001  # Volume fraction
B6 = B1 / B2  # Mass ratio
B7 = B6 - 1  # Net growth
B8 = 60 * B3  # Exposure (s)
B9 = B4 * B8  # Accumulated strain
B10 = 4 * B9 * B5 / pi  # Ideal growth
B11 = B7 / B10  # Efficiency

print('Mass ratio = ', format(B6, ".8g"), sep="")
print('Net growth = ', format(B7, ".8g"), sep="")
print('Exposure (s) = ', format(B8, ".8g"), sep="")
print('Accumulated strain = ', format(B9, ".8g"), sep="")
print('Ideal growth = ', format(B10, ".8g"), sep="")
print('Efficiency = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 / B2
    B7 = B6 - 1
    B8 = 60 * B3
    B9 = B4 * B8
    B10 = 4 * B9 * B5 / pi
    B11 = B7 / B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Initial count (millions/L)', 'Efficiency']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Initial count (millions/L)')
ax.set_ylabel('Efficiency')
ax.set_title("SLS04 · Example 1")
ax.grid(alpha=0.2)
plt.show()
