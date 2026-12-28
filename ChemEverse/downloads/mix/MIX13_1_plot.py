from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 1.0  # Torque (N m)
B2 = 25.0  # Yield stress (Pa)
B3 = 1.0  # Height ratio (–)
B4 = 0.5  # Tank diameter (m)
B5 = pi * B3 / 2  # Side coefficient (–)
B6 = pi / 6  # End coefficient (–)
B7 = B5 + B6  # Torque factor (–)
B8 = (B1 / (B7 * B2)) ** (1 / 3)  # Free cavern diameter (m)
B9 = B7 * B2 * B4 ** 3  # Wall torque (N m)
B10 = B8 / B4  # Diameter ratio (–)

print('Side coefficient (–) = ', format(B5, ".8g"), sep="")
print('End coefficient (–) = ', format(B6, ".8g"), sep="")
print('Torque factor (–) = ', format(B7, ".8g"), sep="")
print('Free cavern diameter (m) = ', format(B8, ".8g"), sep="")
print('Wall torque (N m) = ', format(B9, ".8g"), sep="")
print('Diameter ratio (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = pi * B3 / 2
    B6 = pi / 6
    B7 = B5 + B6
    B8 = (B1 / (B7 * B2)) ** (1 / 3)
    B9 = B7 * B2 * B4 ** 3
    B10 = B8 / B4
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Torque (N m)', 'Diameter ratio (–)', levels, 'Yield stress (Pa)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Torque (N m)')
ax.set_ylabel('Diameter ratio (–)')
ax.set_title("MIX13 · Example 1")
ax.legend(title='Yield stress (Pa)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
