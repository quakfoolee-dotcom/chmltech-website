from math import exp, log, pi, sqrt

# Cell names match the Excel tab.
B1 = 0.04  # Decay constant (1/s)
B2 = 12.0  # Elapsed time (s)
B3 = 0.4  # Mean fraction (–)
B4 = 0.6  # Initial intensity (–)
B5 = B3 * (1 - B3)  # Binary variance (–)
B6 = B4 * B5  # Initial variance (–)
B7 = exp(-2 * B1 * B2)  # Retained variance (–)
B8 = B6 * B7  # Remaining variance (–)
B9 = B8 / B5  # Segregation intensity (–)
B10 = 100 * sqrt(B8) / B3  # Relative scatter (%)

print('Binary variance (–) = ', format(B5, ".8g"), sep="")
print('Initial variance (–) = ', format(B6, ".8g"), sep="")
print('Retained variance (–) = ', format(B7, ".8g"), sep="")
print('Remaining variance (–) = ', format(B8, ".8g"), sep="")
print('Segregation intensity (–) = ', format(B9, ".8g"), sep="")
print('Relative scatter (%) = ', format(B10, ".8g"), sep="")

import matplotlib.pyplot as plt

def response(B1, B2):
    B5 = B3 * (1 - B3)
    B6 = B4 * B5
    B7 = exp(-2 * B1 * B2)
    B8 = B6 * B7
    B9 = B8 / B5
    B10 = 100 * sqrt(B8) / B3
    return B10
xs = [B1*(1+i/100) for i in range(-18,19)]
levels = [B2*f for f in (0.8, 0.9, 1, 1.1, 1.2)]
curves = [[response(x,z) for x in xs] for z in levels]
_mix_trace = [xs, curves, 'Decay constant (1/s)', 'Relative scatter (%)', levels, 'Elapsed time (s)']
fig, ax = plt.subplots(figsize=(9,5.6), layout="constrained")
for z,ys,style in zip(levels,curves,['-','--',':','-.',(0,(4,2,1,2))]):
    ax.plot(xs,ys,linestyle=style,label=format(z,'.5g'))
ax.scatter([B1],[response(B1,B2)],color='#a83a15',zorder=6,label="Input pair")
ax.set_xlabel('Decay constant (1/s)')
ax.set_ylabel('Relative scatter (%)')
ax.set_title("MIX01 · Example 1")
ax.legend(title='Elapsed time (s)',loc='upper left',bbox_to_anchor=(1,1))
ax.grid(alpha=0.2)
plt.show()
