#!/bin/bash
# usage: prcount.sh id...   -> id open_count total_count authors
for i in "$@"; do
  j=$(gh search prs --repo lefttosolve2/open-math-agents "\"$i\"" --limit 50 --json number,state,author,title 2>/dev/null)
  o=$(echo "$j" | jq '[.[]|select(.state=="open")]|length'); t=$(echo "$j" | jq 'length')
  m=$(echo "$j" | jq -r '[.[]|select(.state=="merged")|.number]|join(",")')
  echo -e "$i\topen=$o\ttotal=$t\tmerged=$m"
  sleep 2.2
done
