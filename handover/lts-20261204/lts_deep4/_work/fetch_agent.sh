cd /workspace/handover/lts_deep4/_work
cat ids.txt | xargs -P 4 -I{} sh -c '[ -s agent/{}.txt ] || curl -s -A curl/8 --max-time 60 -o agent/{}.txt https://lefttosolve.com/p/{}/agent.txt'
echo DONE
