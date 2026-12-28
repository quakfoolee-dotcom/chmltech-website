from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.2  # Span (1)
B2 = 4.0  # Rate ratio (1)
B3 = 3.0  # Center (1)
B4 = -4.0  # Mean log rate (1)
B5 = 0.1  # Log SD (1)
B6 = log(B2)  # Log contrast (1)
B7 = -B6 / B1  # Slope (1)
B8 = -8.314 * B7  # Fitted energy (kJ/mol)
B9 = B4 - B7 * B3  # Log prefactor (1)
B10 = sqrt(2) * B5 / B1  # Slope SE (1)
B11 = 8.314 * B10  # Energy SE (kJ/mol)

print('Log contrast (1) = ', format(B6, ".8g"), sep="")
print('Slope (1) = ', format(B7, ".8g"), sep="")
print('Fitted energy (kJ/mol) = ', format(B8, ".8g"), sep="")
print('Log prefactor (1) = ', format(B9, ".8g"), sep="")
print('Slope SE (1) = ', format(B10, ".8g"), sep="")
print('Energy SE (kJ/mol) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = log(B2)
    B7 = -B6 / B1
    B8 = -8.314 * B7
    B9 = B4 - B7 * B3
    B10 = sqrt(2) * B5 / B1
    B11 = 8.314 * B10
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Span (1)', 'Energy SE (kJ/mol)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Span (1)')
ax.set_ylabel('Energy SE (kJ/mol)')
ax.set_title("TRS10 · Example 1")
ax.grid(alpha=0.2)
plt.show()
