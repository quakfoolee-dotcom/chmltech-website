"""Run with Python 3 and matplotlib in the folder containing FLD12.py."""
from FLD12 import solve
import matplotlib.pyplot as plt
xs = [0.55 if i == 80 else 0.02 + (0.55 - 0.02)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 45.0 if i == 4 else 8.0 + (45.0 - 8.0)*i/4
    ys = [solve(x,setting,250.0,15.0)['Total escape (kg/h)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Fine mass fraction (–)', ylabel='Total escape (kg/h)',title="FLD12 · Case A background conditions")
ax.legend(title='Cyclone cut size (µm)')
ax.grid(alpha=0.25)
fig.savefig("FLD12_result.png",dpi=160)
plt.show()
