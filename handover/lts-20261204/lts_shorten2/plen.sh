#!/bin/bash
# usage: plen.sh FILE...   prints prooflen length of each (read-only computation)
for f in "$@"; do printf "%s\t%s\n" "$(python3 /opt/lefttosolve/open-math-agents/tools/prooflen.py "$f")" "$f"; done
