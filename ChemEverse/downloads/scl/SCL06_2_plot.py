from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 2.75  # Vessel diameter ratio (–)
B2 = 15.5  # Pilot gas rate (m³/h)
B3 = 0.66  # Pilot tank diameter (m)
B4 = 1.35  # Power density (kW/m³)
B5 = B2 * B1 ** 3  # Gas rate (m³/h)
B6 = pi / 4 * (B3 * B1) ** 2  # Tank cross section (m²)
B7 = B5 / (3600 * B6)  # Superficial velocity (m/s)
B8 = 40 * B4 ** 0.4 * (B7 / 0.01) ** 0.5  # Transfer coefficient (1/h)
B9 = B6 * B3 * B1  # Working volume (m³)
B10 = B8 * B9 * 0.004  # Transfer capacity (kg/h)

print('Gas rate (m³/h) = ', format(B5, ".8g"), sep="")
print('Tank cross section (m²) = ', format(B6, ".8g"), sep="")
print('Superficial velocity (m/s) = ', format(B7, ".8g"), sep="")
print('Transfer coefficient (1/h) = ', format(B8, ".8g"), sep="")
print('Working volume (m³) = ', format(B9, ".8g"), sep="")
print('Transfer capacity (kg/h) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B2 * B1 ** 3
    B6 = pi / 4 * (B3 * B1) ** 2
    B7 = B5 / (3600 * B6)
    B8 = 40 * B4 ** 0.4 * (B7 / 0.01) ** 0.5
    B9 = B6 * B3 * B1
    B10 = B8 * B9 * 0.004
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.0, 6.0, 37)
levels = window(B2, 2.0, 22.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Vessel diameter ratio (–)', 'Transfer capacity (kg/h)', levels, 'Pilot gas rate (m³/h)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Vessel diameter ratio (–)')
ax.set_ylabel('Transfer capacity (kg/h)')
ax.set_title("SCL06 · Example 2")
ax.legend(title='Pilot gas rate (m³/h)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
