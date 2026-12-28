from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 5.0  # Capacity ratio (–)
B2 = 0.67  # Cost exponent (–)
B3 = 0.63  # Utilization (–)
B4 = 10.9  # Annual discount rate (%)
B5 = 2 * B1 ** B2  # Installed cost (M CAD)
B6 = 1000 * B1 * B3  # Saleable output (t/y)
B7 = B6 * 0.00045  # Annual contribution (M CAD/y)
B8 = (1 - (1 + B4 / 100) ** (-10)) / (B4 / 100)  # Present worth factor (y)
B9 = B7 * B8  # Discounted contribution (M CAD)
B10 = B9 / B5  # Benefit to cost ratio (–)

print('Installed cost (M CAD) = ', format(B5, ".8g"), sep="")
print('Saleable output (t/y) = ', format(B6, ".8g"), sep="")
print('Annual contribution (M CAD/y) = ', format(B7, ".8g"), sep="")
print('Present worth factor (y) = ', format(B8, ".8g"), sep="")
print('Discounted contribution (M CAD) = ', format(B9, ".8g"), sep="")
print('Benefit to cost ratio (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 2 * B1 ** B2
    B6 = 1000 * B1 * B3
    B7 = B6 * 0.00045
    B8 = (1 - (1 + B4 / 100) ** (-10)) / (B4 / 100)
    B9 = B7 * B8
    B10 = B9 / B5
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 1.5, 11.5, 37)
levels = window(B2, 0.4, 0.8, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Capacity ratio (–)', 'Benefit to cost ratio (–)', levels, 'Cost exponent (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Capacity ratio (–)')
ax.set_ylabel('Benefit to cost ratio (–)')
ax.set_title("SCL19 · Example 2")
ax.legend(title='Cost exponent (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
