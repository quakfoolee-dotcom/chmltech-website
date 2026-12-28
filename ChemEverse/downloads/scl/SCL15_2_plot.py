from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 44.0  # Larger pilot time (s)
B2 = 20.8  # Smaller pilot time (s)
B3 = 2.15  # Pilot length ratio (–)
B4 = 6.3  # Holdout length ratio (–)
B5 = B1 / B2  # Time ratio (–)
B6 = log(B3)  # Log length separation (–)
B7 = log(B5) / B6  # Fitted exponent (–)
B8 = log(B4) / B6  # Extrapolation factor (–)
B9 = B2 * B4 ** B7  # Predicted time (s)
B10 = B9 / 110  # Predicted to observed ratio (–)

print('Time ratio (–) = ', format(B5, ".8g"), sep="")
print('Log length separation (–) = ', format(B6, ".8g"), sep="")
print('Fitted exponent (–) = ', format(B7, ".8g"), sep="")
print('Extrapolation factor (–) = ', format(B8, ".8g"), sep="")
print('Predicted time (s) = ', format(B9, ".8g"), sep="")
print('Predicted to observed ratio (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 / B2
    B6 = log(B3)
    B7 = log(B5) / B6
    B8 = log(B4) / B6
    B9 = B2 * B4 ** B7
    B10 = B9 / 110
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 30.0, 70.0, 37)
levels = window(B2, 10.0, 26.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Larger pilot time (s)', 'Predicted to observed ratio (–)', levels, 'Smaller pilot time (s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Larger pilot time (s)')
ax.set_ylabel('Predicted to observed ratio (–)')
ax.set_title("SCL15 · Example 2")
ax.legend(title='Smaller pilot time (s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
