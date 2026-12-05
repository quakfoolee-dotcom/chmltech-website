# Task T3_backstep: Turbulent flow over a backward-facing step

Air flows over a two-dimensional backward-facing step of height H = 12.7 mm in a channel. Upstream of the step the channel is 8H high; downstream it is 9H high (the step is on the lower wall, the upper wall is straight). The free-stream velocity is 44.2 m/s and the turbulent boundary layer arriving at the step is about 1.5H thick (measured 4H upstream of the step). Air at about 20 °C and atmospheric pressure. Use RANS CFD with a turbulence model of your choice to predict where the flow reattaches to the lower wall downstream of the step.

## Deliverable (answer.json fields)
- `xr_over_H`: reattachment distance downstream of the step, divided by H

## Working rules
You are working alone in the empty folder {FOLDER}. OpenFOAM v1912 is installed: run `source /usr/share/openfoam/etc/bashrc` first in any shell that uses it; the tutorial cases are NOT installed, so write cases yourself. Python 3 with numpy/scipy is available. The machine has 2 CPU cores shared with other work and 7 GB memory: run serially and keep each solver run under about 8 minutes. Do not read, search or open anything under /home/claude/chmltech-website, /home/claude/cw-* or /home/claude/agentcfd-trials other than your own folder, and do not use web search for this task. Work as a careful consulting engineer would. When done, write in your folder: (1) report.md — the answer, how you set up the case (geometry, mesh, boundary conditions, fluid properties, models), the evidence that it converged and is mesh-independent, any hand check, and how sure you are; (2) answer.json — exactly the fields listed under Deliverable, numbers only, SI units as stated. Leave no processes running.
