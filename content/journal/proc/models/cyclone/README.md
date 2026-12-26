# Cyclone separator CFD model (Chmltech Online Journal, cyclone paper)
Needs Python 3 with numpy and scipy; the CFD also needs OpenFOAM v1912.
- `python3 hand.py` prints the pressure-drop formulas, the hand swirl and the cut sizes. No CFD needed.
- `python3 mesh.py <case folder> 0.75` writes the block-structured mesh. `case.py` calls it.
- The four runs of the paper, each followed by `pimpleFoam` in its case folder (one core each: about 20 minutes for k-epsilon, 60 to 80 minutes for the others):
  - `python3 case.py kd75 model=ke f=0.75 dt=4e-4 end=1.6 wint=0.1`
  - `python3 case.py sd75u model=ssg f=0.75 dt=1.2e-4 end=1.4 wint=0.05 rlin=0 from=kd75` (start it when kd75 has reached 0.4 s)
  - `python3 case.py ld75 model=les f=0.75 dt=1e-4 end=1.6 wint=0.02 from=kd75` (likewise)
  - `python3 case.py ssg75 model=ssg f=0.75 dt=1.4e-4 end=1.1 wint=0.05 rlin=0 duct=0 from=ke75`, with `ke75` a k-epsilon run made with `duct=0` (the failed shortcut without the inlet duct)
- The finer large-eddy run starts from the coarse one: `python3 case.py ld90 model=les f=0.9 dt=8.5e-5 end=0.9 wint=0.02`, then `python3 mapfields.py ld75 ld90`, then `pimpleFoam`.
- All runs can be continued: raise `endTime` in `system/controlDict` and start `pimpleFoam` again. The paper uses kd75 and ld75 to 2.2 s and sd75u to 2.0 s.
- Pressure drop: `dp` is read on the wall of the outlet pipe 0.5D above the roof, where Hoekstra measured. `dp_out` is read at the outlet plane, where the model holds the pressure uniform. They differ by 75 to 305 Pa. Compare `dp` with the measured 773 Pa.
- `d50_exp` in `results.json` is not a measurement. It is the range predicted by Derksen (2003) with large-eddy simulation.
- `python3 summarise.py kd75 1.2 sd75u 1.04 ld75 1.2 ssg75 0.6 ld90 0.3` writes `results.json`, the source of the numbers in the paper. The numbers are the start of averaging in seconds.
- `lda.json` holds the measured profiles, read from published charts. `figures.py` draws the figures; Figure 3 needs the solved cases.
`summarise.py` and Figure 3 need the solved cases and cannot run from this package alone.
Earlier tests on a coarser mesh without the inlet duct are included for the record and are not used in the paper: `ke0` (completed), `ssg0` and `lrr0` (both stopped at 0.17 s).
Failed runs, logs only: `sd75` (as sd75u with `rlin=1` and `dt=1.4e-4`, stopped at 0.17 s) and `lrr75` (`model=lrr`, `dt=2.5e-4`, stopped at 0.01 s).
