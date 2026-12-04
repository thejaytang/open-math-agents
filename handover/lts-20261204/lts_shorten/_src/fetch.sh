#!/bin/bash
# fetch merged main proofs slowly with backoff (read-only GET)
cd /workspace/handover/lts_shorten/_src/main
ids="$@"
for id in $ids; do
  [ -s "$id.lean" ] && continue
  for try in 1 2 3 4; do
    code=$(curl -s -o "$id.tmp" -w '%{http_code}' "https://raw.githubusercontent.com/lefttosolve2/open-math-agents/main/proofs/$id.lean")
    echo "$(date +%T) $code $id try$try"
    if [ "$code" = 200 ]; then mv "$id.tmp" "$id.lean"; break; fi
    rm -f "$id.tmp"
    [ "$code" = 404 ] && break
    sleep $((60*try))
  done
  sleep 15
done
echo DONE
