from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.9  # Diameter ratio (–)
B2 = 0.94  # Speed exponent (–)
B3 = 5.6  # Pilot speed (1/s)
B4 = 0.215  # Pilot diameter (m)
B5 = B1 ** (-B2)  # Speed ratio (–)
B6 = B5 * B3  # Large speed (1/s)
B7 = B4 * B1  # Large diameter (m)
B8 = pi * B6 * B7  # Tip speed (m/s)
B9 = B5 ** 3 * B1 ** 2  # Power density ratio (–)
B10 = 0.6 * B6 * B7 ** 3  # Large discharge (m³/s)

print('Speed ratio (–) = ', format(B5, ".8g"), sep="")
print('Large speed (1/s) = ', format(B6, ".8g"), sep="")
print('Large diameter (m) = ', format(B7, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B8, ".8g"), sep="")
print('Power density ratio (–) = ', format(B9, ".8g"), sep="")
print('Large discharge (m³/s) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 ** (-B2)
    B6 = B5 * B3
    B7 = B4 * B1
    B8 = pi * B6 * B7
    B9 = B5 ** 3 * B1 ** 2
    B10 = 0.6 * B6 * B7 ** 3
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Diameter ratio (–)', 'Large discharge (m³/s)', levels, 'Speed exponent (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Diameter ratio (–)')
ax.set_ylabel('Large discharge (m³/s)')
ax.set_title("MIX19 · Example 2")
ax.legend(title='Speed exponent (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
