#!/bin/bash
# CFD series Part 2: solve the backward-facing step (Gartling 1990, Re = 800) on two meshes, then export.
# Medium 600 x 40 cells (~35 s); fine 1200 x 80 cells started from the medium result (~7 min). Serial, OpenFOAM v1912.
set -e
cd "$(dirname "$0")"
source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1 || true
rm -rf run_m run_f
python3 make_case.py run_m 600 20 && (cd run_m && blockMesh > log.blockMesh 2>&1 && simpleFoam > log.simpleFoam 2>&1)
python3 make_case.py run_f 1200 40 && (cd run_f && blockMesh > log.blockMesh 2>&1 && mapFields ../run_m -consistent -sourceTime latestTime > log.mapFields 2>&1 && simpleFoam > log.simpleFoam 2>&1)
python3 export.py
