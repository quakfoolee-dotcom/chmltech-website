from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.5  # Downstream distance (m)
B2 = 45.0  # Eddy diffusivity (mm²/s)
B3 = 0.3  # Transport speed (m/s)
B4 = 5.0  # Initial width (mm)
B5 = B1 / B3  # Travel time (s)
B6 = 2 * B2 * B5  # Added variance (mm²)
B7 = B4 ** 2 + B6  # Final variance (mm²)
B8 = sqrt(B7)  # Plume width (mm)
B9 = sqrt(2 * log(2)) * B8  # Half-height radius (mm)
B10 = 100 * B4 ** 2 / B7  # Retained peak (%)

print('Travel time (s) = ', format(B5, ".8g"), sep="")
print('Added variance (mm²) = ', format(B6, ".8g"), sep="")
print('Final variance (mm²) = ', format(B7, ".8g"), sep="")
print('Plume width (mm) = ', format(B8, ".8g"), sep="")
print('Half-height radius (mm) = ', format(B9, ".8g"), sep="")
print('Retained peak (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 / B3
    B6 = 2 * B2 * B5
    B7 = B4 ** 2 + B6
    B8 = sqrt(B7)
    B9 = sqrt(2 * log(2)) * B8
    B10 = 100 * B4 ** 2 / B7
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Downstream distance (m)', 'Retained peak (%)', levels, 'Eddy diffusivity (mm²/s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Downstream distance (m)')
ax.set_ylabel('Retained peak (%)')
ax.set_title("MIX08 · Example 1")
ax.legend(title='Eddy diffusivity (mm²/s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
