from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 90.0  # Release (kJ/min)
B2 = 100.0  # Initial capacity (kJ/K)
B3 = 5.0  # Inflow (kJ/(min K))
B4 = 5.0  # Conductance (kJ/(min K))
B5 = 20.0  # Time (min)
B6 = B2 + B3 * B5  # Capacity (kJ/K)
B7 = log(B6 / B2) / B3  # Integrated inverse capacity (min K/kJ)
B8 = B3 + B4  # Coefficient (kJ/(min K))
B9 = B1 / B8 * (1 - exp(-B8 * B7))  # Rise (K)
B10 = B6 * B9  # Stored (kJ)
B11 = B1 * B5 - B10  # Jacket heat (kJ)

print('Capacity (kJ/K) = ', format(B6, ".8g"), sep="")
print('Integrated inverse capacity (min K/kJ) = ', format(B7, ".8g"), sep="")
print('Coefficient (kJ/(min K)) = ', format(B8, ".8g"), sep="")
print('Rise (K) = ', format(B9, ".8g"), sep="")
print('Stored (kJ) = ', format(B10, ".8g"), sep="")
print('Jacket heat (kJ) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B2 + B3 * B5
    B7 = log(B6 / B2) / B3
    B8 = B3 + B4
    B9 = B1 / B8 * (1 - exp(-B8 * B7))
    B10 = B6 * B9
    B11 = B1 * B5 - B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Release (kJ/min)', 'Jacket heat (kJ)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Release (kJ/min)')
ax.set_ylabel('Jacket heat (kJ)')
ax.set_title("TRS11 · Example 1")
ax.grid(alpha=0.2)
plt.show()
