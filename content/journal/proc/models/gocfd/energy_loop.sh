#!/bin/bash
# Core 2: energy studies. Waits for the running lab pass, then repeats lab/scale/quench (cached, so only new flows cost
# time) until the flow queue has finished, then a final pass and the decomposition check.
cd "$(dirname "$0")"
while pgrep -f "studies.py lab" > /dev/null; do sleep 15; done
while true; do
  done_flag=$(grep -c "flow queue done" STATUS_events.log 2>/dev/null)
  for s in lab scale quench; do python3 studies.py $s >> study_$s.log 2>&1; done
  [ "$done_flag" -ge 1 ] && break
  sleep 60
done
python3 studies.py check >> study_check.log 2>&1
echo "energy loop done $(date)" >> STATUS_events.log
