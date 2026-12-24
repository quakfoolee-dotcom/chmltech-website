#!/bin/bash
# Flow queue on core 1 (restarted after the pimple end-time tolerance fix).
cd "$(dirname "$0")"
python3 flowqueue.py v10:auto:0.2:laminar:medium v10:auto:0.05:sst:medium v100:auto:0.2:sst:medium v100:auto:0.05:sst:medium v1000:auto:0.2:sst:medium v1000:auto:0.05:sst:medium v10:auto:0.05:laminar:medium v05:auto:0.0025:sst:medium v10:auto:0.0025:sst:medium v100:auto:0.0025:sst:medium v1000:auto:0.0025:sst:medium v100:auto:0.05:sst:coarse v1000:auto:10:laminar:medium >> queueB.log 2>&1
echo "flow queue done $(date)" >> STATUS_events.log
