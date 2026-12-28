from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 10.0  # Engulfment rate (1/s)
B2 = 130.0  # Contact time (ms)
B3 = 8.0  # Exchange rate (1/s)
B4 = 6.0  # Initial excess (g/L)
B5 = B1 * B2 / 1000  # Engulfment exposure (–)
B6 = exp(B5)  # Volume ratio (–)
B7 = B4 / B6  # Engulfed excess (g/L)
B8 = B3 * B2 / 1000  # Exchange exposure (–)
B9 = B4 * exp(-B8)  # Exchange excess (g/L)
B10 = B7 / B9  # Prediction ratio (–)

print('Engulfment exposure (–) = ', format(B5, ".8g"), sep="")
print('Volume ratio (–) = ', format(B6, ".8g"), sep="")
print('Engulfed excess (g/L) = ', format(B7, ".8g"), sep="")
print('Exchange exposure (–) = ', format(B8, ".8g"), sep="")
print('Exchange excess (g/L) = ', format(B9, ".8g"), sep="")
print('Prediction ratio (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 * B2 / 1000
    B6 = exp(B5)
    B7 = B4 / B6
    B8 = B3 * B2 / 1000
    B9 = B4 * exp(-B8)
    B10 = B7 / B9
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Engulfment rate (1/s)', 'Prediction ratio (–)', levels, 'Contact time (ms)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Engulfment rate (1/s)')
ax.set_ylabel('Prediction ratio (–)')
ax.set_title("MIX10 · Example 1")
ax.legend(title='Contact time (ms)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
