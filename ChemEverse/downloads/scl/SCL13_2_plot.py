from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 24.0  # Campaign duration (h)
B2 = 32.0  # Correlation time (min)
B3 = 2.3  # Start-up exclusion (h)
B4 = 1.35  # Reading deviation (g/L)
B5 = 60 * (B1 - B3)  # Stable window (min)
B6 = B5 / 2  # Nominal sample count (–)
B7 = exp(-2 / B2)  # Lag-one correlation (–)
B8 = (1 + B7) / (1 - B7)  # Inflation factor (–)
B9 = B6 / B8  # Effective sample count (–)
B10 = B4 / sqrt(B9)  # Mean standard error (g/L)

print('Stable window (min) = ', format(B5, ".8g"), sep="")
print('Nominal sample count (–) = ', format(B6, ".8g"), sep="")
print('Lag-one correlation (–) = ', format(B7, ".8g"), sep="")
print('Inflation factor (–) = ', format(B8, ".8g"), sep="")
print('Effective sample count (–) = ', format(B9, ".8g"), sep="")
print('Mean standard error (g/L) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = 60 * (B1 - B3)
    B6 = B5 / 2
    B7 = exp(-2 / B2)
    B8 = (1 + B7) / (1 - B7)
    B9 = B6 / B8
    B10 = B4 / sqrt(B9)
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 10.0, 50.0, 37)
levels = window(B2, 5.0, 45.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Campaign duration (h)', 'Mean standard error (g/L)', levels, 'Correlation time (min)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Campaign duration (h)')
ax.set_ylabel('Mean standard error (g/L)')
ax.set_title("SCL13 · Example 2")
ax.legend(title='Correlation time (min)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
