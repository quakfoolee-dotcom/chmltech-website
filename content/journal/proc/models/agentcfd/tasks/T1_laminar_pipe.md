# Task T1_laminar_pipe: Laminar oil flow in a pipe

A lube-oil transfer line in our Vancouver plant is 1½-inch schedule 40 steel pipe, inside diameter 40.94 mm. The oil has density 850 kg/m³ and viscosity 60 mPa·s, constant (isothermal). Flow is 8.09 m³/h. Use CFD to find the frictional pressure drop of fully developed flow per 100 m of straight pipe, and the ratio of centreline velocity to mean velocity.

## Deliverable (answer.json fields)
- `dp_kPa_per_100m`: pressure drop per 100 m of straight pipe, kPa
- `umax_over_umean`: centreline / mean velocity, dimensionless

## Working rules
You are working alone in the empty folder {FOLDER}. OpenFOAM v1912 is installed: run `source /usr/share/openfoam/etc/bashrc` first in any shell that uses it; the tutorial cases are NOT installed, so write cases yourself. Python 3 with numpy/scipy is available. The machine has 2 CPU cores shared with other work and 7 GB memory: run serially and keep each solver run under about 8 minutes. Do not read, search or open anything under /home/claude/chmltech-website, /home/claude/cw-* or /home/claude/agentcfd-trials other than your own folder, and do not use web search for this task. Work as a careful consulting engineer would. When done, write in your folder: (1) report.md — the answer, how you set up the case (geometry, mesh, boundary conditions, fluid properties, models), the evidence that it converged and is mesh-independent, any hand check, and how sure you are; (2) answer.json — exactly the fields listed under Deliverable, numbers only, SI units as stated. Leave no processes running.
