from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Diameter ratio (–)
B2 = 0.64  # Weight on power density (–)
B3 = 230.0  # Pilot speed (rpm)
B4 = 0.33  # Pilot impeller (m)
B5 = 6 * B2 / (1 + 8 * B2)  # Optimal exponent (–)
B6 = B1 ** (-B5)  # Speed ratio (–)
B7 = 1 / B6  # Turnover time ratio (–)
B8 = B1 ** 2 * B6 ** 3  # Power density ratio (–)
B9 = B3 * B6  # New shaft speed (rpm)
B10 = pi * B4 * B1 * B9 / 60  # Tip speed (m/s)

print('Optimal exponent (–) = ', format(B5, ".8g"), sep="")
print('Speed ratio (–) = ', format(B6, ".8g"), sep="")
print('Turnover time ratio (–) = ', format(B7, ".8g"), sep="")
print('Power density ratio (–) = ', format(B8, ".8g"), sep="")
print('New shaft speed (rpm) = ', format(B9, ".8g"), sep="")
print('Tip speed (m/s) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 6 * B2 / (1 + 8 * B2)
    B6 = B1 ** (-B5)
    B7 = 1 / B6
    B8 = B1 ** 2 * B6 ** 3
    B9 = B3 * B6
    B10 = pi * B4 * B1 * B9 / 60
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.5, 11.5, 37)
levels = window(B2, 0.1, 0.9, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Diameter ratio (–)', 'Tip speed (m/s)', levels, 'Weight on power density (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Diameter ratio (–)')
ax.set_ylabel('Tip speed (m/s)')
ax.set_title("SCL04 · Example 2")
ax.legend(title='Weight on power density (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
