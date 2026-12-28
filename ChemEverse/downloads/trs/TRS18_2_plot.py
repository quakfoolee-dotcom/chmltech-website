from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 25  # Observed (K)
B2 = 20  # Median (K)
B3 = 0.25  # Latent log SD
B4 = 0.1  # Sensor log SD
B5 = B1 / B2  # Ratio
B6 = log(B5)  # Log error
B7 = B6 / B3  # Latent score
B8 = B3 ** 2 + B4 ** 2  # Total log variance
B9 = sqrt(B8)  # Predictive log SD
B10 = B6 / B9  # Predictive score

print('Ratio = ', format(B5, ".8g"), sep="")
print('Log error = ', format(B6, ".8g"), sep="")
print('Latent score = ', format(B7, ".8g"), sep="")
print('Total log variance = ', format(B8, ".8g"), sep="")
print('Predictive log SD = ', format(B9, ".8g"), sep="")
print('Predictive score = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1):
    B5 = B1 / B2
    B6 = log(B5)
    B7 = B6 / B3
    B8 = B3 ** 2 + B4 ** 2
    B9 = sqrt(B8)
    B10 = B6 / B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
ys = [response(x) for x in xs]
if max(ys)-min(ys) <= 1e-12*max(map(abs,ys)):
    ys = [ys[18]]*len(xs)
_trs_trace = [xs, ys, 'Observed (K)', 'Predictive score']
fig, ax = plt.subplots(figsize=(6.4,3.6), layout="constrained")
ax.plot(xs, ys, color="#2342c8")
ax.scatter([B1], [response(B1)], color="#cf4a29", zorder=4)
ax.set_xlabel('Observed (K)')
ax.set_ylabel('Predictive score')
ax.set_title("TRS18 · Example 2")
ax.grid(alpha=0.2)
plt.show()
