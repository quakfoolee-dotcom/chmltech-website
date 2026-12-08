#!/bin/bash
# resumable driver for the cavity work: OpenFOAM reference meshes, then the inverse search and nine PINN runs two at a time
cd "$(dirname "$0")"
while pgrep -f run1d.sh >/dev/null; do sleep 20; done
python3 cav_foam.py post re100_n32 re100_n64 re100_n128 >> runs/cav_foam.log 2>&1 || exit 1
printf '%s\n' "foam invsearch" "pinn base 0" "pinn base 1" "pinn base 2" "pinn bc10 0" "pinn bc10 1" "pinn bc10 2" "pinn inv 0" "pinn inv 1" "pinn inv 2" \
 | xargs -P 2 -L 1 ./job.sh >> runs/cav_queue.log 2>&1
echo ALLDONE >> runs/cav_queue.log
