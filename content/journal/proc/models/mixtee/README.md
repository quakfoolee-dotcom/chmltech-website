# Mixing tee model (Chmltech Online Journal, mixing tee paper)
Needs Python 3 with numpy and scipy; the CFD also needs OpenFOAM v1912 and the Python packages trimesh and manifold3d.
- `python3 hand.py` prints the mixed temperature, the momentum ratio and the share of a temperature swing that reaches the metal. No CFD needed.
- `exp.py` holds the benchmark measurements read from the charts of NEA/CSNI/R(2011)5.
- The runs, in order; each is solved in its case folder with the solver named after it. `h` is the cell size in mm; a case made with `from=` copies the mesh of that case, so the first two lines make the two meshes:
  - `python3 case.py rans model=sst h=5 end=500 wint=250` then `rhoSimpleFoam` (makes the 5 mm mesh; `steady` is a continuation of this run)
  - `python3 case.py mesh75 model=sst h=7.5 end=300 wint=150` then `rhoSimpleFoam` (makes the coarse mesh and a starting field)
  - `python3 case.py st75 model=sst end=3000 wint=100 from=mesh75` then `rhoSimpleFoam` (the steady solver that does not settle)
  - `python3 case.py ur75 model=urans dt=0.006 end=16 wint=0.03 from=mesh75` then `rhoPimpleFoam` (the averaged model used in the paper)
  - `python3 case.py lc model=les dt=0.004 end=12 wint=0.032 from=<an earlier large-eddy field on the same mesh>` then `rhoPimpleFoam`
  - the same with `h=5`, `dt=0.003`, `end=9`, `wint=0.03` for the finer run `lf`
- Beside each time-marching run start `python3 monitor.py <case> <start of averaging>`; it records the wall temperatures and deletes the large fields. Create a file named `finished` in the case folder when the solver has ended.
- The paper's two large-eddy runs were started from the discarded runs that had a loosely solved temperature equation, so that the flow was already developed. The first 4 s (coarse) and 3 s (finer) were left out of the averages. Starting from `mesh75` works too and needs a few seconds more.
- `lc2` continues `lc` for another 11.6 s (`case.py lc2 ... from=lc`); `python3 merge.py lc 4 lc2 lcc` joins the two records.
- `ur5` is the averaged model on the finer mesh: `python3 case.py ur5 model=urans dt=0.006 end=14 wint=0.06 h=5 from=steady`, with `kOmegaSSTCoeffs { Prt 0.85; }` added in `constant/turbulenceProperties`. `steady` is an earlier iterated run on that mesh that did not conserve heat (mixed temperature off); it is kept only as a starting field.
- Turbulent Prandtl number in the flow: 1.0 (software default) in all other averaged runs, 0.85 in the wall function.
- The hand results in `hand.py` illustrate what matters. They are not a fatigue assessment and must not be used to accept a tee.
- `python3 summarise.py st75 lcc 4 lf 3 ur75 8 ur5 10 steady` writes `results.json`, the source of the numbers in the paper. `figures.py` draws the figures. Both need the solved runs and cannot run from this package alone.
