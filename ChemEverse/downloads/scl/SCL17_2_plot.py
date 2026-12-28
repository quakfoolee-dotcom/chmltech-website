from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 11.0  # Required output (t/h)
B2 = 6.4  # Train rating (t/h)
B3 = 0.791  # Train availability (–)
B4 = 0.915  # Shared service availability (–)
B5 = 4 * B2  # Installed capacity (t/h)
B6 = 3 * B2  # One train down (t/h)
B7 = 4 * B3  # Mean active trains (–)
B8 = B7 * B2  # Conditional output (t/h)
B9 = B8 * B4  # Calendar capacity (t/h)
B10 = B9 / B1  # Mean capacity coverage (–)

print('Installed capacity (t/h) = ', format(B5, ".8g"), sep="")
print('One train down (t/h) = ', format(B6, ".8g"), sep="")
print('Mean active trains (–) = ', format(B7, ".8g"), sep="")
print('Conditional output (t/h) = ', format(B8, ".8g"), sep="")
print('Calendar capacity (t/h) = ', format(B9, ".8g"), sep="")
print('Mean capacity coverage (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 4 * B2
    B6 = 3 * B2
    B7 = 4 * B3
    B8 = B7 * B2
    B9 = B8 * B4
    B10 = B9 / B1
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 4.0, 24.0, 37)
levels = window(B2, 1.0, 9.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Required output (t/h)', 'Mean capacity coverage (–)', levels, 'Train rating (t/h)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Required output (t/h)')
ax.set_ylabel('Mean capacity coverage (–)')
ax.set_title("SCL17 · Example 2")
ax.legend(title='Train rating (t/h)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
