from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1  # Feedback
B2 = 1  # Cubic coefficient
B3 = 0.3  # Trial bias
B4 = B1 / (3 * B2)  # Squared turn
B5 = -sqrt(B4)  # Cold fold coordinate
B6 = B2 * B5 ** 3  # Cubic contribution
B7 = B6 - B1 * B5  # Upper bias
B8 = B7 - B3  # Signed distance
B9 = 2 * B7  # Full width

print('Squared turn = ', format(B4, ".8g"), sep="")
print('Cold fold coordinate = ', format(B5, ".8g"), sep="")
print('Cubic contribution = ', format(B6, ".8g"), sep="")
print('Upper bias = ', format(B7, ".8g"), sep="")
print('Signed distance = ', format(B8, ".8g"), sep="")
print('Full width = ', format(B9, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B4 = B1 / (3 * B2)
    B5 = -sqrt(B4)
    B6 = B2 * B5 ** 3
    B7 = B6 - B1 * B5
    B8 = B7 - B3
    B9 = 2 * B7
    return B9
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Feedback', 'Full width']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Feedback')
ax.set_ylabel('Full width')
ax.set_title("TRS16 · Example 2")
ax.grid(alpha=0.2)
plt.show()
