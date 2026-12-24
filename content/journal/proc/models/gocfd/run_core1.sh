#!/bin/bash
# Core 1 after the flow queue: quench studies, then (after the core-2 scale studies) the whole-feed checks of Eq. (2).
cd "$(dirname "$0")"
while ! grep -q "flow queue done" STATUS_events.log 2>/dev/null; do sleep 30; done
CORE1=1 python3 studies.py quench >> study_quench.log 2>&1
while ! grep -q "energy loop done" STATUS_events.log 2>/dev/null; do sleep 30; done
CORE1=1 python3 studies.py check >> study_check.log 2>&1
echo "core1 studies done $(date)" >> STATUS_events.log
