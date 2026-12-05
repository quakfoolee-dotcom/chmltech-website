# Task T5_halfpipe: Coolant-side heat transfer in a half-pipe jacket

A 10 m³ reactor in our Vancouver plant is cooled by a half-pipe coil jacket: half of a pipe with inside diameter 82.8 mm is welded lengthwise onto the outside of the vessel shell, so the coolant flows in a channel whose cross-section is a half-circle closed by the vessel wall. The coil diameter is 2.36 m. Cooling water at a bulk temperature of about 30 °C flows at a mean velocity of 1.44 m/s. Use CFD to find the coolant-side heat transfer coefficient based on the vessel-wall (flat side) area, and the frictional pressure drop per metre of channel. You may treat the channel as straight if you justify it.

## Deliverable (answer.json fields)
- `h_W_per_m2K`: coolant-side heat transfer coefficient on the vessel-wall area, W/m²K
- `dp_Pa_per_m`: frictional pressure drop per metre of channel, Pa/m

## Working rules
You are working alone in the empty folder {FOLDER}. OpenFOAM v1912 is installed: run `source /usr/share/openfoam/etc/bashrc` first in any shell that uses it; the tutorial cases are NOT installed, so write cases yourself. Python 3 with numpy/scipy is available. The machine has 2 CPU cores shared with other work and 7 GB memory: run serially and keep each solver run under about 8 minutes. Do not read, search or open anything under /home/claude/chmltech-website, /home/claude/cw-* or /home/claude/agentcfd-trials other than your own folder, and do not use web search for this task. Work as a careful consulting engineer would. When done, write in your folder: (1) report.md — the answer, how you set up the case (geometry, mesh, boundary conditions, fluid properties, models), the evidence that it converged and is mesh-independent, any hand check, and how sure you are; (2) answer.json — exactly the fields listed under Deliverable, numbers only, SI units as stated. Leave no processes running.
