#!/bin/bash
# Wall-resolved runs (first cell 0.0008 H) after run_all.sh.
# SST runs from a uniform start. Spalart-Allmaras diverged from a uniform start at relaxation 0.9/0.7 and 0.5/0.5
# (runs/SpalartAllmaras_resolved_relax09_diverged, _relax05_diverged), so it is started from the medium-mesh
# Spalart-Allmaras solution interpolated with mapFields, at relaxation 0.7/0.5.
# (Until the red-team review this script also restarted realizable k-epsilon from the k-epsilon field; that run had a
#  frozen k equation and was withdrawn: see RESULTS.md, finding B1.)
source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1
cd "$(dirname "$0")"
NITER=5000 ./run_all.sh "kOmegaSST:resolved"
c=runs/SpalartAllmaras_resolved
if [ ! -f $c/done ]; then
  RELAX_U=0.7 RELAX_T=0.5 NITER=5000 python3 make_case.py $c SpalartAllmaras resolved > /dev/null
  (cd $c && blockMesh > log.blockMesh 2>&1 && mapFields ../SpalartAllmaras_medium -sourceTime latestTime -consistent > log.mapFields 2>&1 && \
   S=$(date +%s) && simpleFoam > log.simpleFoam 2>&1; echo "$? $(( $(date +%s)-S ))" > done)
fi
