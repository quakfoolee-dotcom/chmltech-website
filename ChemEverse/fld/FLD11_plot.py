"""Run with Python 3 and matplotlib in the folder containing FLD11.py."""
from FLD11 import solve
import matplotlib.pyplot as plt
xs = [65.0 if i == 80 else 5.0 + (65.0 - 5.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 0.16 if i == 4 else 0.015 + (0.16 - 0.015)*i/4
    ys = [solve(x,setting,3.0,4.0)['Overall conversion (%)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Mean residence time (s)', ylabel='Overall conversion (%)',title="FLD11 · Case A background conditions")
ax.legend(title='First-order rate (1/s)')
ax.grid(alpha=0.25)
fig.savefig("FLD11_result.png",dpi=160)
plt.show()
