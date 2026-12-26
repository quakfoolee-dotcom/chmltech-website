# Bracket design with few simulations (V3, paper B5 of the series "AI for smart manufacturing")

Companion to *Designing a Lighter Bracket With Few Simulations*, Chmltech Online Journal, Vol. 106, Issue 54.

| File | What it does |
|---|---|
| `fea.py` | Plane-stress finite element model of the bracket; run it alone for the checks against handbook values |
| `design_V1.py` | Compares the search methods; writes `results_V1.json` (about 45 minutes on two cores) |
| `topo_V1.py` | Free-form design by topology optimization, cut out and checked; writes `topo_V1.json` (about two minutes) |
| `checks_V2.py` | Buckling, random designs with the thickness rule, plain margins, other first sketches, finer meshes; writes `checks_V2.json` (about 40 minutes) |
| `checks_V3.py` | Random steps without a model, pin that can tilt, thickness for buckling, plate to buy, weld length, other pin load; writes `checks_V3.json` (about 20 minutes) |
| `calculix_V3.py` | The same bracket in other software (needs CalculiX, command `ccx`), with its own mesh and loads |
| `ckpt.py` | Keeps finished jobs on disk, so an interrupted run continues where it stopped |

Python 3 with numpy, scipy, scikit-learn, scikit-image, gmsh and scikit-fem. A study model, not a design tool: welds, side loads, fatigue and real plate flatness are not checked.

Changelog
- V1 (Dec 22 2026): first version.
- V2 (Dec 22 2026), after a check of the model and text: `checks_V2.py` added.
- V3 (Dec 26 2026), after a further check of the model and text: `checks_V3.py` and `calculix_V3.py` added. The V1 and V2 results are unchanged. Buckling factors with the pin "held" assume that the whole edge of the
  hole stays flat; `checks_V3.json` gives the factors for a pin held at one point.
