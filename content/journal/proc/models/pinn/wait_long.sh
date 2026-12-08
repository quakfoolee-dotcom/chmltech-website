#!/bin/bash
# start the long-L-BFGS cavity run once only one other PINN job is left running (one core free)
cd "$(dirname "$0")"
until [ "$(ls runs/cav_base_s*.json runs/cav_bc10_s*.json runs/cav_inv_s*.json 2>/dev/null | wc -l)" -ge 8 ] || grep -q ALLDONE runs/cav_queue.log 2>/dev/null; do sleep 30; done
./job.sh pinn long 0 >> runs/cav_queue.log 2>&1
echo LONGDONE >> runs/cav_queue.log
