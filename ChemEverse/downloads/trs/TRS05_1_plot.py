from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.8  # Shape (1)
B2 = 2.0  # Bi (1)
B3 = exp(2 * B1)  # Exponential (1)
B4 = (B3 - 1) / (B3 + 1)  # Tanh (1)
B5 = (exp(B1) + exp(-B1)) / 2  # Cosh (1)
B6 = 2 * B1 * B4 / B2  # Surface (1)
B7 = B6 + 2 * log(B5)  # Centre (1)
B8 = 2 * B1 ** 2 * exp(-B7)  # Source δ (1)

print('Exponential (1) = ', format(B3, ".8g"), sep="")
print('Tanh (1) = ', format(B4, ".8g"), sep="")
print('Cosh (1) = ', format(B5, ".8g"), sep="")
print('Surface (1) = ', format(B6, ".8g"), sep="")
print('Centre (1) = ', format(B7, ".8g"), sep="")
print('Source δ (1) = ', format(B8, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B3 = exp(2 * B1)
    B4 = (B3 - 1) / (B3 + 1)
    B5 = (exp(B1) + exp(-B1)) / 2
    B6 = 2 * B1 * B4 / B2
    B7 = B6 + 2 * log(B5)
    B8 = 2 * B1 ** 2 * exp(-B7)
    return B8
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Shape (1)', 'Source δ (1)']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Shape (1)')
ax.set_ylabel('Source δ (1)')
ax.set_title("TRS05 · Example 1")
ax.grid(alpha=0.2)
plt.show()
