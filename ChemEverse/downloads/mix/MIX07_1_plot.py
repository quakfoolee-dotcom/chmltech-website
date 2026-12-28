from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 10.0  # Exchange rate (L/s)
B2 = 600.0  # Vessel volume (L)
B3 = 0.3  # Zone fraction (–)
B4 = 5.0  # Residual contrast (%)
B5 = B2 * B3  # First zone (L)
B6 = B2 - B5  # Second zone (L)
B7 = B1 / B5  # First rate (1/s)
B8 = B1 / B6  # Second rate (1/s)
B9 = 1 / (B7 + B8)  # Contrast time (s)
B10 = -B9 * log(B4 / 100)  # Blend time (s)

print('First zone (L) = ', format(B5, ".8g"), sep="")
print('Second zone (L) = ', format(B6, ".8g"), sep="")
print('First rate (1/s) = ', format(B7, ".8g"), sep="")
print('Second rate (1/s) = ', format(B8, ".8g"), sep="")
print('Contrast time (s) = ', format(B9, ".8g"), sep="")
print('Blend time (s) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B2 * B3
    B6 = B2 - B5
    B7 = B1 / B5
    B8 = B1 / B6
    B9 = 1 / (B7 + B8)
    B10 = -B9 * log(B4 / 100)
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Exchange rate (L/s)', 'Blend time (s)', levels, 'Vessel volume (L)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Exchange rate (L/s)')
ax.set_ylabel('Blend time (s)')
ax.set_title("MIX07 · Example 1")
ax.legend(title='Vessel volume (L)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
