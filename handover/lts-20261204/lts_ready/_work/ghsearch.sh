#!/usr/bin/env bash
# read-only GitHub search; one output file
out=ghsearch.jsonl; : > $out
while read -r id; do
  [ -z "$id" ] && continue
  for st in open merged; do
    j=$(gh api -X GET search/issues -f q="repo:lefttosolve2/open-math-agents type:pr is:$st in:title \"$id\"" -f per_page=50 --jq "{id:\"$id\",st:\"$st\",total:.total_count,items:[.items[]|{n:.number,u:.user.login,t:.title[0:80],c:.created_at,closed:.closed_at}]}" 2>&1)
    if echo "$j" | grep -q '429\|rate limit\|secondary'; then echo "{\"id\":\"$id\",\"st\":\"$st\",\"error\":\"rate\"}" >> $out; sleep 60; else echo "$j" >> $out; fi
    sleep 2.5
  done
done < ids.txt
echo DONE >> $out
