from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 40.0  # Reagent (mol)
B2 = 2.0  # Coefficient (mol/mol)
B3 = 60.0  # Release (kJ/mol extent)
B4 = 0.5  # Conversion (1)
B5 = 20.0  # Mass (kg)
B6 = 3.0  # Specific heat (kJ/kg K)
B7 = B1 / B2  # Maximum extent (mol)
B8 = B7 * B3  # Potential (kJ)
B9 = B7 * B4  # Actual extent (mol)
B10 = B9 * B3  # Heat released (kJ)
B11 = B5 * B6  # Capacity (kJ/K)
B12 = B10 / B11  # Rise (K)

print('Maximum extent (mol) = ', format(B7, ".8g"), sep="")
print('Potential (kJ) = ', format(B8, ".8g"), sep="")
print('Actual extent (mol) = ', format(B9, ".8g"), sep="")
print('Heat released (kJ) = ', format(B10, ".8g"), sep="")
print('Capacity (kJ/K) = ', format(B11, ".8g"), sep="")
print('Rise (K) = ', format(B12, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B7 = B1 / B2
    B8 = B7 * B3
    B9 = B7 * B4
    B10 = B9 * B3
    B11 = B5 * B6
    B12 = B10 / B11
    return B12
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Reagent (mol)', 'Rise (K)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Reagent (mol)')
ax.set_ylabel('Rise (K)')
ax.set_title("TRS02 · Example 1")
ax.grid(alpha=0.2)
plt.show()
