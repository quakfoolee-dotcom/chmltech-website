from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 9.0  # Scale ratio (–)
B2 = 0.155  # Exponent deviation (–)
B3 = 0.075  # Log intercept deviation (–)
B4 = 0.125  # Log discrepancy deviation (–)
B5 = log(B1)  # Log scale ratio (–)
B6 = (B2 * B5) ** 2  # Slope variance contribution (–)
B7 = B3 ** 2 + B4 ** 2  # Other variance (–)
B8 = sqrt(B6 + B7)  # Combined log deviation (–)
B9 = 100 * B6 / B8 ** 2  # Exponent share (%)
B10 = exp(1.959964 * B8)  # Upper 97.5% factor (–)

print('Log scale ratio (–) = ', format(B5, ".8g"), sep="")
print('Slope variance contribution (–) = ', format(B6, ".8g"), sep="")
print('Other variance (–) = ', format(B7, ".8g"), sep="")
print('Combined log deviation (–) = ', format(B8, ".8g"), sep="")
print('Exponent share (%) = ', format(B9, ".8g"), sep="")
print('Upper 97.5% factor (–) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = log(B1)
    B6 = (B2 * B5) ** 2
    B7 = B3 ** 2 + B4 ** 2
    B8 = sqrt(B6 + B7)
    B9 = 100 * B6 / B8 ** 2
    B10 = exp(1.959964 * B8)
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 2.0, 22.0, 37)
levels = window(B2, 0.02, 0.22, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Scale ratio (–)', 'Upper 97.5% factor (–)', levels, 'Exponent deviation (–)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Scale ratio (–)')
ax.set_ylabel('Upper 97.5% factor (–)')
ax.set_title("SCL16 · Example 2")
ax.legend(title='Exponent deviation (–)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
