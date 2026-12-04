#!/usr/bin/env bash
# Pre-submit official check of ONE proof. NEVER submit / push / fetch / pr create / gh write.
# usage: run_one.sh <id> <srcfile>
set -uo pipefail
source /opt/lefttosolve/env.sh
export LEAN_NUM_THREADS=2 OMA_FC=/workspace/lts_submit/fc OMA_BATCH=0
unset OMA_ORDER_CHECK
P=/workspace/handover/lts_ready/precheck
export TMPDIR=$P/tmp
id="$1"; src="$2"; D=$P/$id; mkdir -p "$D"; out=$D/check.raw.txt
cd $P/_repo || exit 4
{
echo "== precheck id=$id start $(date '+%F %T %Z')"
echo "src=$src"
cp -a "$src" "$D/proof.lean"
echo "sha256 $(sha256sum "$D/proof.lean")"
cp "$D/proof.lean" "proofs/$id.lean"
echo "prooflen $(python3 tools/prooflen.py "proofs/$id.lean")"
python3 - "proofs/$id.lean" <<'PY'
import re,sys,importlib.util
spec=importlib.util.spec_from_file_location('pl','tools/prooflen.py'); pl=importlib.util.module_from_spec(spec); spec.loader.exec_module(pl)
c=pl.strip(open(sys.argv[1]).read(),keep_whitespace=True)
print("sorry_in_code:", bool(re.search(r'\bsorry\b|sorryAx|\badmit\b',c)))
PY
while :; do av=$(free -m | awk '/^Mem:/{print $7}'); [ "$av" -ge 6000 ] && break; echo "mem avail ${av}MB <6000, waiting $(date +%T)"; sleep 30; done
echo "mem avail ${av}MB; waiting for check.lock $(date +%T)"
(
  exec 7>>/opt/lefttosolve/runs/check.lock
  flock -w 2700 7 || { echo LOCK_TIMEOUT; exit 2; }
  echo "lock acquired $(date +%T)"
  rm -f .oma/verdict.json
  tools/oma.sh check "$id"; echo "check_rc=$?"
  echo "check finished $(date +%T)"
)
[ -f .oma/verdict.json ] && cp .oma/verdict.json "$D/verdict.json" && python3 - "$D/verdict.json" <<'PY'
import json,sys,re
d=json.load(open(sys.argv[1])); log=d.get("log","")
print("VERDICT", d.get("verdict"), "|", d.get("reason"))
m=re.search(r"depends on axioms: \[(.*?)\]", log, re.S); print("AXIOMS", m.group(1).replace("\n"," ") if m else ("none" if "does not depend on any axioms" in log else "?"))
PY
rm -f "proofs/$id.lean"
echo "done $(date '+%F %T %Z')"
} > "$out" 2>&1
grep -E '^(VERDICT|AXIOMS|prooflen|sorry_in_code|LOCK|check_rc)' "$out"
