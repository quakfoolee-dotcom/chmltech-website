#!/bin/bash
# Second pass (after an interruption of hp_W0): the first-cell ladder and the temperature-solve timings. Resumable.
cd "$(dirname "$0")"
while pgrep -f "queue.sh" >/dev/null; do sleep 20; done
source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1
rm -rf cases/hp_W0     # its first run was killed part-way; start it clean
python3 halfpipe.py run hp_W0 hp_W2 hp_W3 hp_W4
python3 thermal_time.py hp_Lm1 hp_L0 hp_L1 hp_L2 hp_L3 hp_W0 hp_W2 hp_W3 hp_W4
echo QUEUE2_DONE
