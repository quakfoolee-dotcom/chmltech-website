from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.038  # Channel miss given intact supply (–)
B2 = 0.0145  # Common outage probability (–)
B3 = 7.5  # Demands per year (1/y)
B4 = 6.75  # Observation period (y)
B5 = B1 ** 2  # Independent pair unavailability (–)
B6 = (1 - B2) * B5  # Independent contribution (–)
B7 = B2 + B6  # Both indications lost (–)
B8 = 100 * B2 / B7  # Common outage share (%)
B9 = B3 * B4  # Expected demands (–)
B10 = B9 * B7  # Expected joint losses (events)

print('Independent pair unavailability (–) = ', format(B5, ".8g"), sep="")
print('Independent contribution (–) = ', format(B6, ".8g"), sep="")
print('Both indications lost (–) = ', format(B7, ".8g"), sep="")
print('Common outage share (%) = ', format(B8, ".8g"), sep="")
print('Expected demands (–) = ', format(B9, ".8g"), sep="")
print('Expected joint losses (events) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 ** 2
    B6 = (1 - B2) * B5
    B7 = B2 + B6
    B8 = 100 * B2 / B7
    B9 = B3 * B4
    B10 = B9 * B7
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 0.01, 0.09, 37)
levels = window(B2, 0.001, 0.021, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Channel miss given intact supply (–)', 'Expected joint losses (events)', levels, 'Common outage probability (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Channel miss given intact supply (–)')
ax.set_ylabel('Expected joint losses (events)')
ax.set_title("SCL18 · Example 2")
ax.legend(title='Common outage probability (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
