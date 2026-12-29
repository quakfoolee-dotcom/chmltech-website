"""Run with Python 3 and matplotlib in the folder containing FLD02.py."""
from FLD02 import solve
import matplotlib.pyplot as plt
xs = [0.6 if i == 80 else 0.02 + (0.6 - 0.02)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 140.0 if i == 4 else 40.0 + (140.0 - 40.0)*i/4
    ys = [solve(x,setting,400.0,0.9)['External area (m²/m³ solid)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Fine volume fraction (–)', ylabel='External area (m²/m³ solid)',title="FLD02 · Case A background conditions")
ax.legend(title='Fine diameter (µm)')
ax.grid(alpha=0.25)
fig.savefig("FLD02_result.png",dpi=160)
plt.show()
