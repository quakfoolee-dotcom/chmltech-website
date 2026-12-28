from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.02  # Initial coefficient (1/min)
B2 = 2.0  # Feedback number (1)
B3 = max(0, 1 - 1 / B2)  # Peak conversion (1)
B4 = B3 / 2  # Midpoint (1)
B5 = exp(-B2 * 0)  # Initial integrand (1)
B6 = exp(-B2 * B4) / (1 - B4)  # Middle integrand (1)
B7 = exp(-B2 * B3) / (1 - B3)  # Final integrand (1)
B8 = B3 * (B5 + 4 * B6 + B7) / (6 * B1)  # Time to peak (min)

print('Peak conversion (1) = ', format(B3, ".8g"), sep="")
print('Midpoint (1) = ', format(B4, ".8g"), sep="")
print('Initial integrand (1) = ', format(B5, ".8g"), sep="")
print('Middle integrand (1) = ', format(B6, ".8g"), sep="")
print('Final integrand (1) = ', format(B7, ".8g"), sep="")
print('Time to peak (min) = ', format(B8, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B3 = max(0, 1 - 1 / B2)
    B4 = B3 / 2
    B5 = exp(-B2 * 0)
    B6 = exp(-B2 * B4) / (1 - B4)
    B7 = exp(-B2 * B3) / (1 - B3)
    B8 = B3 * (B5 + 4 * B6 + B7) / (6 * B1)
    return B8
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Initial coefficient (1/min)', 'Time to peak (min)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Initial coefficient (1/min)')
ax.set_ylabel('Time to peak (min)')
ax.set_title("TRS13 · Example 2")
ax.grid(alpha=0.2)
plt.show()
