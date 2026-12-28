from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 60.0  # Initial load (g)
B2 = 100.0  # Final liquid (L)
B3 = 50.0  # Liquid assay (mg/L)
B4 = 10.0  # Dry solids (kg)
B5 = 1.8  # Surface assay (g/kg)
B6 = B2 * B3 / 1000  # Mobile load (g)
B7 = B4 * B5  # Bound load (g)
B8 = B6 + B7  # Residual (g)
B9 = B1 - B8  # Export inferred (g)
B10 = B9 - 35  # Unclosed mass (g)
B11 = 100 * B10 / B1  # Relative gap (%)

print('Mobile load (g) = ', format(B6, ".8g"), sep="")
print('Bound load (g) = ', format(B7, ".8g"), sep="")
print('Residual (g) = ', format(B8, ".8g"), sep="")
print('Export inferred (g) = ', format(B9, ".8g"), sep="")
print('Unclosed mass (g) = ', format(B10, ".8g"), sep="")
print('Relative gap (%) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B2 * B3 / 1000
    B7 = B4 * B5
    B8 = B6 + B7
    B9 = B1 - B8
    B10 = B9 - 35
    B11 = 100 * B10 / B1
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'Initial load (g)', 'Relative gap (%)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Initial load (g)')
ax.set_ylabel('Relative gap (%)')
ax.set_title("SLS17 · Example 2")
ax.grid(alpha=0.2)
plt.show()
