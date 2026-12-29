"""Run with Python 3 and matplotlib in the folder containing FLD15.py."""
from FLD15 import solve
import matplotlib.pyplot as plt
xs = [0.99 if i == 80 else 0.1 + (0.99 - 0.1)*i/80 for i in range(81)]
fig, ax = plt.subplots(figsize=(10, 6), layout="constrained")
for i,style in enumerate(['-', '--', ':', '-.', (0,(8,2))]):
    setting = 500.0 if i == 4 else 40.0 + (500.0 - 40.0)*i/4
    ys = [solve(x,setting,40.0,100.0)['Conversion time (s)'] for x in xs]
    ax.plot(xs,ys,ls=style,lw=2.2,label=f"{setting:g}")
ax.set(xlabel='Target conversion (–)', ylabel='Conversion time (s)',title="FLD15 · Case A background conditions")
ax.legend(title='Diffusion time scale (s)')
ax.grid(alpha=0.25)
fig.savefig("FLD15_result.png",dpi=160)
plt.show()
