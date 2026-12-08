#!/bin/bash
# red-team rerun B2: the cavity inverse PINN for three seeds with an L-BFGS cap of 10,000 evaluations (resumable)
cd "$(dirname "$0")"
printf '%s\n' "pinn invlong 1" "pinn invlong 2" "pinn invlong 0" | xargs -P 2 -L 1 ./job.sh >> runs/invlong_queue.log 2>&1
echo INVLONGDONE >> runs/invlong_queue.log
