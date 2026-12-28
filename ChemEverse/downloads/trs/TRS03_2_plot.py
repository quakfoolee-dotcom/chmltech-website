from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.08  # Upper k (1/min)
B2 = 0.02  # Lower k (1/min)
B3 = 300.0  # Lower T (K)
B4 = 320.0  # Upper T (K)
B5 = 310.0  # Target T (K)
B6 = log(B1 / B2)  # Log ratio (1)
B7 = 1 / B3 - 1 / B4  # Reciprocal gap (1/K)
B8 = B6 / B7  # Thermal parameter (K)
B9 = 8.314 * B8 / 1000  # Activation (kJ/mol)
B10 = B2 * exp(B8 * (1 / B3 - 1 / B5))  # Interpolated k (1/min)
B11 = log(2) / B10  # Half-life (min)

print('Log ratio (1) = ', format(B6, ".8g"), sep="")
print('Reciprocal gap (1/K) = ', format(B7, ".8g"), sep="")
print('Thermal parameter (K) = ', format(B8, ".8g"), sep="")
print('Activation (kJ/mol) = ', format(B9, ".8g"), sep="")
print('Interpolated k (1/min) = ', format(B10, ".8g"), sep="")
print('Half-life (min) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = log(B1 / B2)
    B7 = 1 / B3 - 1 / B4
    B8 = B6 / B7
    B9 = 8.314 * B8 / 1000
    B10 = B2 * exp(B8 * (1 / B3 - 1 / B5))
    B11 = log(2) / B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Upper k (1/min)', 'Half-life (min)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Upper k (1/min)')
ax.set_ylabel('Half-life (min)')
ax.set_title("TRS03 · Example 2")
ax.grid(alpha=0.2)
plt.show()
