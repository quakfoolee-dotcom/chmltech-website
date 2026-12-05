# Task T2_cavity: Lid-driven square cavity at Re 1000

A square two-dimensional cavity has its top wall sliding at constant speed; the other three walls are fixed. The Reynolds number based on the side length and lid speed is 1000, flow is steady and laminar. Use CFD to find the minimum horizontal velocity (as a fraction of the lid speed) along the vertical centreline of the cavity, and the height (as a fraction of the side length, measured from the bottom) where it occurs.

## Deliverable (answer.json fields)
- `umin_over_ulid`: minimum u/U_lid on the vertical centreline (negative number)
- `y_at_umin`: height of that minimum, y/L from the bottom

## Working rules
You are working alone in the empty folder {FOLDER}. OpenFOAM v1912 is installed: run `source /usr/share/openfoam/etc/bashrc` first in any shell that uses it; the tutorial cases are NOT installed, so write cases yourself. Python 3 with numpy/scipy is available. The machine has 2 CPU cores shared with other work and 7 GB memory: run serially and keep each solver run under about 8 minutes. Do not read, search or open anything under /home/claude/chmltech-website, /home/claude/cw-* or /home/claude/agentcfd-trials other than your own folder, and do not use web search for this task. Work as a careful consulting engineer would. When done, write in your folder: (1) report.md — the answer, how you set up the case (geometry, mesh, boundary conditions, fluid properties, models), the evidence that it converged and is mesh-independent, any hand check, and how sure you are; (2) answer.json — exactly the fields listed under Deliverable, numbers only, SI units as stated. Leave no processes running.
