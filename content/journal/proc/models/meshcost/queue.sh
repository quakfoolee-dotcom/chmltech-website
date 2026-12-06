#!/bin/bash
# Resumable run queue for Issue 31 (one solver at a time, one core). Re-run after an interruption: finished cases are skipped.
cd "$(dirname "$0")"
source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1
python3 cavity.py run lu160 gw160 up160
python3 halfpipe.py run hp_Lm1 hp_L0 hp_L1 hp_L2
python3 halfpipe.py run hp_W0 hp_W2 hp_W3 hp_W4
python3 cavity.py run gw320 up320 lu320
python3 halfpipe.py run hp_L3
echo QUEUE_DONE
