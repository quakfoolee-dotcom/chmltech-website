"""Run with Python 3 and matplotlib in the folder containing FLD16.py."""
from FLD16 import solve
import matplotlib.pyplot as plt
xs = [300.0 if i == 80 else 60.0 + (300.0 - 60.0)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 5.0 if i == 4 else 0.5 + (5.0 - 0.5)*i/4
    ys = [solve(x,setting,1.0,80.0)['Available duty margin (kW)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Released power (kW)', ylabel='Available duty margin (kW)',title="FLD16 · Case A background conditions")
ax.legend(title='Coil conductance (kW/K)')
ax.grid(alpha=0.25)
fig.savefig("FLD16_result.png",dpi=160)
plt.show()
