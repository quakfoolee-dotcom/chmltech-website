#!/bin/bash
# Red-team follow-up: first-cell ladder at a fixed growth rate, its temperature timings, and memory probes. Resumable.
cd "$(dirname "$0")"
source /usr/share/openfoam/etc/bashrc >/dev/null 2>&1
python3 halfpipe.py run hp_G0 hp_G2 hp_G3 hp_G4
python3 thermal_time.py hp_G0 hp_G2 hp_G3 hp_G4
python3 mem_probe.py
echo QUEUE3_DONE
