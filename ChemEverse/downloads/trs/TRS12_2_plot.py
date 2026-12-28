from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 50.0  # Delivered (mol)
B2 = 1000.0  # Recorded heat (kJ)
B3 = 40.0  # Molar release (kJ/mol)
B4 = 120.0  # Plan (mol)
B5 = 40.0  # Initial capacity (kJ/K)
B6 = B2 / B3  # Consumed (mol)
B7 = B1 - B6  # Residual (mol)
B8 = 100 * B7 / B4  # Plan fraction (%)
B9 = B5 + 0.5 * B1  # Capacity (kJ/K)
B10 = B7 * B3  # Residual heat (kJ)
B11 = B10 / B9  # Rise (K)

print('Consumed (mol) = ', format(B6, ".8g"), sep="")
print('Residual (mol) = ', format(B7, ".8g"), sep="")
print('Plan fraction (%) = ', format(B8, ".8g"), sep="")
print('Capacity (kJ/K) = ', format(B9, ".8g"), sep="")
print('Residual heat (kJ) = ', format(B10, ".8g"), sep="")
print('Rise (K) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B2 / B3
    B7 = B1 - B6
    B8 = 100 * B7 / B4
    B9 = B5 + 0.5 * B1
    B10 = B7 * B3
    B11 = B10 / B9
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Delivered (mol)', 'Rise (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Delivered (mol)')
ax.set_ylabel('Rise (K)')
ax.set_title("TRS12 · Example 2")
ax.grid(alpha=0.2)
plt.show()
