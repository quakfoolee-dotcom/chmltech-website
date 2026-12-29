"""Run with Python 3 and matplotlib in the folder containing FLD04.py."""
from FLD04 import solve
import matplotlib.pyplot as plt
xs = [850.0 if i == 80 else 100.0 + (850.0 - 100.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 0.54 if i == 4 else 0.36 + (0.54 - 0.36)*i/4
    ys = [solve(x,setting,2500.0,0.9)['Minimum fluidization velocity (m/s)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Volume diameter (µm)', ylabel='Minimum fluidization velocity (m/s)',title="FLD04 · Case A background conditions")
ax.legend(title='Onset voidage (–)')
ax.grid(alpha=0.25)
fig.savefig("FLD04_result.png",dpi=160)
plt.show()
