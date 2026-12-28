from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 12.0  # Measured rise (K)
B2 = 12.0  # Sample capacity (J/K)
B3 = 6.0  # Cell capacity (J/K)
B4 = B2 + B3  # Total capacity (J/K)
B5 = B4 / B2  # Inertia (1)
B6 = B3 * B1  # Cell uptake (J)
B7 = B2 * B1  # Sample uptake (J)
B8 = B6 + B7  # Release (J)
B9 = B8 / B2  # Equivalent rise (K)

print('Total capacity (J/K) = ', format(B4, ".8g"), sep="")
print('Inertia (1) = ', format(B5, ".8g"), sep="")
print('Cell uptake (J) = ', format(B6, ".8g"), sep="")
print('Sample uptake (J) = ', format(B7, ".8g"), sep="")
print('Release (J) = ', format(B8, ".8g"), sep="")
print('Equivalent rise (K) = ', format(B9, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B4 = B2 + B3
    B5 = B4 / B2
    B6 = B3 * B1
    B7 = B2 * B1
    B8 = B6 + B7
    B9 = B8 / B2
    return B9
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Measured rise (K)', 'Equivalent rise (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Measured rise (K)')
ax.set_ylabel('Equivalent rise (K)')
ax.set_title("TRS09 · Example 1")
ax.grid(alpha=0.2)
plt.show()
