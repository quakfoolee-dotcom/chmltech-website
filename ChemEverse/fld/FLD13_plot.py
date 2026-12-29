"""Run with Python 3 and matplotlib in the folder containing FLD13.py."""
from FLD13 import solve
import matplotlib.pyplot as plt
xs = [3.0 if i == 80 else 0.1 + (3.0 - 0.1)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 0.65 if i == 4 else 0.1 + (0.65 - 0.1)*i/4
    ys = [solve(x,setting,1.5,0.8)['Combined conversion (%)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Exchange coefficient (1/s)', ylabel='Combined conversion (%)',title="FLD13 · Case A background conditions")
ax.legend(title='Bubble feed share (–)')
ax.grid(alpha=0.25)
fig.savefig("FLD13_result.png",dpi=160)
plt.show()
