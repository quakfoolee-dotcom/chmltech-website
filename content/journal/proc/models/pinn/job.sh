#!/bin/bash
# one queue item: "foam invsearch" or "pinn <config> <seed>"; PINN items loop over resumable 8-minute calls
cd "$(dirname "$0")"
if [ "$1" = foam ]; then python3 cav_foam.py "$2"; exit; fi
for k in $(seq 1 30); do python3 pinn_cav.py "$2" "$3"; rc=$?; [ $rc -eq 3 ] || exit $rc; done
