#!/bin/bash
# Run the finest meshes of Issue 31 on your own PC (Linux, or Windows with WSL), one case at a time, on one core.
# Usage:  ./run_desktop.sh cavity | jacket | reactor | all
# Needs OpenFOAM v1912 (the Ubuntu/Debian "openfoam" package) and Python 3 with NumPy and SciPy. Every run restarts
# where it stopped if interrupted: just run the same command again. When done, run  python3 collect.py  and send back
# the file it writes (desktop_results.zip, a few hundred kB).
set -eo pipefail
cd "$(dirname "$0")"
BASHRC=${OPENFOAM_BASHRC:-/usr/share/openfoam/etc/bashrc}
if [ ! -f "$BASHRC" ]; then echo "OpenFOAM v1912 not found at $BASHRC (set OPENFOAM_BASHRC to its etc/bashrc)"; exit 1; fi
source "$BASHRC" >/dev/null 2>&1 || true
what=${1:-all}
log() { echo "[$(date '+%Y-%m-%d %H:%M')] $*" | tee -a desktop.log; }
if [ "$what" = cavity ] || [ "$what" = all ]; then
  log "cavity: gw640, then lu640"; (cd ../meshcost && python3 cavity.py run gw640 lu640 && python3 cavity.py post gw640 lu640) | tee -a desktop.log
fi
if [ "$what" = jacket ] || [ "$what" = all ]; then
  log "jacket: hp_L4"; (cd ../meshcost && python3 halfpipe.py run hp_L4 && python3 thermal_time.py hp_L4) | tee -a desktop.log
fi
if [ "$what" = reactor ] || [ "$what" = all ]; then
  log "reactor: pbt_xfine (the longest run)"
  [ -d ../stirred/cases/pbt_xfine ] || python3 ../meshcost/reactor_xfine.py | tee -a desktop.log
  (cd ../stirred && { [ -f cases/pbt_xfine/constant/polyMesh/owner ] || python3 mesh.py cases/pbt_xfine; } \
     && python3 run.py cases/pbt_xfine 1000000 && python3 post.py cases/pbt_xfine > cases/pbt_xfine/post_out.json) | tee -a desktop.log
fi
log "done: $what. Now run  python3 collect.py"
