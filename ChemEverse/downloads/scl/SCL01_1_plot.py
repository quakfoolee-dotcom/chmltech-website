from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 4.0  # Length ratio (–)
B2 = 10.0  # Heat load density (kW/m³)
B3 = 12.0  # Initial area density (m²/m³)
B4 = 400.0  # Overall coefficient (W/m²/K)
B5 = B1 ** 3  # Volume ratio (–)
B6 = B1 ** 2  # Area ratio (–)
B7 = B3 * B6 / B5  # Area density (m²/m³)
B8 = B7 * B4  # Conductance density (W/m³/K)
B9 = B2 / B7  # Wall heat flux (kW/m²)
B10 = 1000 * B2 / B8  # Required driving difference (K)

print('Volume ratio (–) = ', format(B5, ".8g"), sep="")
print('Area ratio (–) = ', format(B6, ".8g"), sep="")
print('Area density (m²/m³) = ', format(B7, ".8g"), sep="")
print('Conductance density (W/m³/K) = ', format(B8, ".8g"), sep="")
print('Wall heat flux (kW/m²) = ', format(B9, ".8g"), sep="")
print('Required driving difference (K) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 ** 3
    B6 = B1 ** 2
    B7 = B3 * B6 / B5
    B8 = B7 * B4
    B9 = B2 / B7
    B10 = 1000 * B2 / B8
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.0, 11.0, 37)
levels = window(B2, 3.0, 23.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Length ratio (–)', 'Required driving difference (K)', levels, 'Heat load density (kW/m³)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Length ratio (–)')
ax.set_ylabel('Required driving difference (K)')
ax.set_title("SCL01 · Example 1")
ax.legend(title='Heat load density (kW/m³)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
