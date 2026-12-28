from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 50.0  # Fouled flux (L/(m² h))
B2 = 90.0  # Rinsed flux (L/(m² h))
B3 = 120.0  # Clean flux (L/(m² h))
B4 = B3 / B1  # Total ratio before
B5 = B3 / B2  # Total ratio after
B6 = B4 - 1  # Added ratio before
B7 = B5 - 1  # Added ratio after
B8 = B6 - B7  # Removed ratio
B9 = 100 * B8 / B6  # Removal (%)

print('Total ratio before = ', format(B4, ".8g"), sep="")
print('Total ratio after = ', format(B5, ".8g"), sep="")
print('Added ratio before = ', format(B6, ".8g"), sep="")
print('Added ratio after = ', format(B7, ".8g"), sep="")
print('Removed ratio = ', format(B8, ".8g"), sep="")
print('Removal (%) = ', format(B9, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B4 = B3 / B1
    B5 = B3 / B2
    B6 = B4 - 1
    B7 = B5 - 1
    B8 = B6 - B7
    B9 = 100 * B8 / B6
    return B9
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Fouled flux (L/(m² h))', 'Removal (%)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Fouled flux (L/(m² h))')
ax.set_ylabel('Removal (%)')
ax.set_title("SLS14 · Example 2")
ax.grid(alpha=0.2)
plt.show()
