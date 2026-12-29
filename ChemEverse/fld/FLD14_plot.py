"""Run with Python 3 and matplotlib in the folder containing FLD14.py."""
from FLD14 import solve
import matplotlib.pyplot as plt
xs = [6.0 if i == 80 else 1.0 + (6.0 - 1.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 0.65 if i == 4 else 0.38 + (0.65 - 0.38)*i/4
    ys = [solve(x,setting,1800.0,16.0)['Head margin (kPa)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Standpipe fill (m)', ylabel='Head margin (kPa)',title="FLD14 · Case A background conditions")
ax.legend(title='Standpipe voidage (–)')
ax.grid(alpha=0.25)
fig.savefig("FLD14_result.png",dpi=160)
plt.show()
