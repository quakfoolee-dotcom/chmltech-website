from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.38  # Half-span in log scale (–)
B2 = 0.128  # Log response noise (–)
B3 = 8.0  # Pairs of endpoint runs (–)
B4 = 2.15  # Prediction log distance (–)
B5 = 2 * B3  # Total runs (–)
B6 = B5 * B1 ** 2  # Design spread (–)
B7 = B6 / B2 ** 2  # Slope information (–)
B8 = 1 / sqrt(B7)  # Slope standard error (–)
B9 = B2 / sqrt(B5)  # Intercept standard error (–)
B10 = sqrt(B9 ** 2 + (B4 * B8) ** 2)  # Fitted mean error (log units)

print('Total runs (–) = ', format(B5, ".8g"), sep="")
print('Design spread (–) = ', format(B6, ".8g"), sep="")
print('Slope information (–) = ', format(B7, ".8g"), sep="")
print('Slope standard error (–) = ', format(B8, ".8g"), sep="")
print('Intercept standard error (–) = ', format(B9, ".8g"), sep="")
print('Fitted mean error (log units) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 2 * B3
    B6 = B5 * B1 ** 2
    B7 = B6 / B2 ** 2
    B8 = 1 / sqrt(B7)
    B9 = B2 / sqrt(B5)
    B10 = sqrt(B9 ** 2 + (B4 * B8) ** 2)
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 0.1, 0.9, 37)
levels = window(B2, 0.02, 0.18, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Half-span in log scale (–)', 'Fitted mean error (log units)', levels, 'Log response noise (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Half-span in log scale (–)')
ax.set_ylabel('Fitted mean error (log units)')
ax.set_title("SCL14 · Example 2")
ax.legend(title='Log response noise (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
