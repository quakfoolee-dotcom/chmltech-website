"""Run with Python 3 and matplotlib in the folder containing FLD09.py."""
from FLD09 import solve
import matplotlib.pyplot as plt
xs = [650.0 if i == 80 else 80.0 + (650.0 - 80.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 3.0 if i == 4 else 0.2 + (3.0 - 0.2)*i/4
    ys = [solve(x,setting,2400.0,800.0)['Time to 90% response (s)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Sphere size (µm)', ylabel='Time to 90% response (s)',title="FLD09 · Case A background conditions")
ax.legend(title='Slip speed (m/s)')
ax.grid(alpha=0.25)
fig.savefig("FLD09_result.png",dpi=160)
plt.show()
