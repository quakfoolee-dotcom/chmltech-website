from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.132  # Bypass fraction (–)
B2 = 32.0  # Total flow (L/min)
B3 = 230.0  # Installed volume (L)
B4 = 0.7875  # Active volume fraction (–)
B5 = B1 * B2  # Bypass flow (L/min)
B6 = B2 - B5  # Mixed path flow (L/min)
B7 = B3 * B4  # Active volume (L)
B8 = B7 / B6  # Mixed path mean (min)
B9 = exp(-5 / B8)  # Unreleased main fraction (–)
B10 = 100 * (1 - (1 - B1) * B9)  # Early recovery (%)

print('Bypass flow (L/min) = ', format(B5, ".8g"), sep="")
print('Mixed path flow (L/min) = ', format(B6, ".8g"), sep="")
print('Active volume (L) = ', format(B7, ".8g"), sep="")
print('Mixed path mean (min) = ', format(B8, ".8g"), sep="")
print('Unreleased main fraction (–) = ', format(B9, ".8g"), sep="")
print('Early recovery (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B1 * B2
    B6 = B2 - B5
    B7 = B3 * B4
    B8 = B7 / B6
    B9 = exp(-5 / B8)
    B10 = 100 * (1 - (1 - B1) * B9)
    return B10
def window(center, lower, upper, count):
    if not lower <= center <= upper:
        raise ValueError("Use the chart input range shown in the laboratory")
    # Put the current input on one of the sampled levels, including at a boundary.
    left = round((center-lower)/(upper-lower)*(count-1))
    return ([lower+(center-lower)*k/left for k in range(left)] + [center] +
            [center+(upper-center)*k/(count-1-left) for k in range(1,count-left)])
xs = window(B1, 0.02, 0.34, 37)
levels = window(B2, 5.0, 45.0, 5)
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Bypass fraction (–)', 'Early recovery (%)', levels, 'Total flow (L/min)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Bypass fraction (–)')
ax.set_ylabel('Early recovery (%)')
ax.set_title("SCL08 · Example 2")
ax.legend(title='Total flow (L/min)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
