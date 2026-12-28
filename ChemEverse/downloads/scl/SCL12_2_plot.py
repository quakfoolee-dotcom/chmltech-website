from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 130.0  # Initial drop diameter (µm)
B2 = 0.064  # Evaporation coefficient (mm²/s)
B3 = 1.15  # Mean axial speed (m/s)
B4 = 3.3  # Useful height (m)
B5 = B1 / 1000  # Diameter (mm)
B6 = B5 ** 2 / B2  # Ideal lifetime (s)
B7 = B4 / B3  # Nominal flight time (s)
B8 = B3 * B6  # Required flight distance (m)
B9 = 1000 * sqrt(B2 * B7)  # Largest ideal drop (µm)
B10 = B6 / B7  # Lifetime to flight ratio (–)

print('Diameter (mm) = ', format(B5, ".8g"), sep="")
print('Ideal lifetime (s) = ', format(B6, ".8g"), sep="")
print('Nominal flight time (s) = ', format(B7, ".8g"), sep="")
print('Required flight distance (m) = ', format(B8, ".8g"), sep="")
print('Largest ideal drop (µm) = ', format(B9, ".8g"), sep="")
print('Lifetime to flight ratio (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 / 1000
    B6 = B5 ** 2 / B2
    B7 = B4 / B3
    B8 = B3 * B6
    B9 = 1000 * sqrt(B2 * B7)
    B10 = B6 / B7
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 60.0, 260.0, 37)
levels = window(B2, 0.01, 0.09, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Initial drop diameter (µm)', 'Lifetime to flight ratio (–)', levels, 'Evaporation coefficient (mm²/s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Initial drop diameter (µm)')
ax.set_ylabel('Lifetime to flight ratio (–)')
ax.set_title("SCL12 · Example 2")
ax.legend(title='Evaporation coefficient (mm²/s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
