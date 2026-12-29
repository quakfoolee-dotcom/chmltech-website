"""Run with Python 3 and matplotlib in the folder containing FLD06.py."""
from FLD06 import solve
import matplotlib.pyplot as plt
xs = [0.55 if i == 80 else 0.16 + (0.55 - 0.16)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 140.0 if i == 4 else 15.0 + (140.0 - 15.0)*i/4
    ys = [solve(x,setting,0.1,1.5)['Bubble holdup (%)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Superficial speed (m/s)', ylabel='Bubble holdup (%)',title="FLD06 · Case A background conditions")
ax.legend(title='Bubble diameter (mm)')
ax.grid(alpha=0.25)
fig.savefig("FLD06_result.png",dpi=160)
plt.show()
