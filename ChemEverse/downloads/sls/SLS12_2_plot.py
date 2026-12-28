from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 70.0  # First limit (L/(m² h))
B2 = 42.0  # Second limit (L/(m² h))
B3 = 4.0  # First bulk (g/L)
B4 = 8.0  # Second bulk (g/L)
B5 = 10.0  # Third bulk (g/L)
B6 = B1 - B2  # Flux difference (L/(m² h))
B7 = log(B4 / B3)  # Log ratio
B8 = B6 / B7  # Transfer (L/(m² h))
B9 = exp(B1 / B8)  # First enrichment
B10 = B3 * B9  # Threshold (g/L)
B11 = B8 * log(B10 / B5)  # Third limit (L/(m² h))

print('Flux difference (L/(m² h)) = ', format(B6, ".8g"), sep="")
print('Log ratio = ', format(B7, ".8g"), sep="")
print('Transfer (L/(m² h)) = ', format(B8, ".8g"), sep="")
print('First enrichment = ', format(B9, ".8g"), sep="")
print('Threshold (g/L) = ', format(B10, ".8g"), sep="")
print('Third limit (L/(m² h)) = ', format(B11, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B6 = B1 - B2
    B7 = log(B4 / B3)
    B8 = B6 / B7
    B9 = exp(B1 / B8)
    B10 = B3 * B9
    B11 = B8 * log(B10 / B5)
    return B11
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_sls_trace = [xs, ys, 'First limit (L/(m² h))', 'Third limit (L/(m² h))']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('First limit (L/(m² h))')
ax.set_ylabel('Third limit (L/(m² h))')
ax.set_title("SLS12 · Example 2")
ax.grid(alpha=0.2)
plt.show()
