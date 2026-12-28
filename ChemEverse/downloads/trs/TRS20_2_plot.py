from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 10  # Time (min)
B2 = 0.1  # Common rate (1/min)
B3 = 20  # Available rise (K)
B4 = 20  # Capacity (kJ/K)
B5 = B1 * B2  # Scaled time
B6 = exp(-B5)  # Remaining fraction
B7 = B3 * B4  # Initial heat (kJ)
B8 = B6 * B7  # Residual (kJ)
B9 = B8 * B5  # Stored (kJ)
B10 = B7 - B8 - B9  # Export (kJ)

print('Scaled time = ', format(B5, ".8g"), sep="")
print('Remaining fraction = ', format(B6, ".8g"), sep="")
print('Initial heat (kJ) = ', format(B7, ".8g"), sep="")
print('Residual (kJ) = ', format(B8, ".8g"), sep="")
print('Stored (kJ) = ', format(B9, ".8g"), sep="")
print('Export (kJ) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 * B2
    B6 = exp(-B5)
    B7 = B3 * B4
    B8 = B6 * B7
    B9 = B8 * B5
    B10 = B7 - B8 - B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Time (min)', 'Export (kJ)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Time (min)')
ax.set_ylabel('Export (kJ)')
ax.set_title("TRS20 · Example 2")
ax.grid(alpha=0.2)
plt.show()
