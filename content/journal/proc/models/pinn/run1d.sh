#!/bin/bash
# resumable: each line skips if its runs/<tag>.json exists
cd "$(dirname "$0")"
xargs -P 2 -L 1 python3 pinn1d.py < queue1d.txt > runs/queue1d.log 2>&1
