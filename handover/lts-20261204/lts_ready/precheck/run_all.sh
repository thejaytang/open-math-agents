#!/usr/bin/env bash
P=/workspace/handover/lts_ready/precheck
while IFS=$'\t' read -r id src; do echo "### $id $(date +%T)"; bash $P/run_one.sh "$id" "$src"; done < $P/files.tsv
echo ALLDONE $(date +%T)
