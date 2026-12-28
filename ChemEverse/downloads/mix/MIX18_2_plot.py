from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.076  # Grid difference (N m)
B2 = 2.35  # Supplied order (–)
B3 = 1.65  # Fine-grid torque (N m)
B4 = 0.135  # Phase half-range (N m)
B5 = 2 ** B2  # Error multiplier (–)
B6 = B3 + B1  # Medium torque (N m)
B7 = B6 + B5 * B1  # Coarse torque (N m)
B8 = B1 / (B5 - 1)  # Fine correction (N m)
B9 = B3 - B8  # Limit torque (N m)
B10 = B8 / B4  # Error to phase ratio (–)

print('Error multiplier (–) = ', format(B5, ".8g"), sep="")
print('Medium torque (N m) = ', format(B6, ".8g"), sep="")
print('Coarse torque (N m) = ', format(B7, ".8g"), sep="")
print('Fine correction (N m) = ', format(B8, ".8g"), sep="")
print('Limit torque (N m) = ', format(B9, ".8g"), sep="")
print('Error to phase ratio (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 2 ** B2
    B6 = B3 + B1
    B7 = B6 + B5 * B1
    B8 = B1 / (B5 - 1)
    B9 = B3 - B8
    B10 = B8 / B4
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Grid difference (N m)', 'Error to phase ratio (–)', levels, 'Supplied order (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Grid difference (N m)')
ax.set_ylabel('Error to phase ratio (–)')
ax.set_title("MIX18 · Example 2")
ax.legend(title='Supplied order (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
