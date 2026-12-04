#!/bin/bash
# sig.sh name... : print declaration + next 4 lines from Mathlib/core, matching the last component
ROOTS="/opt/lefttosolve/cache/fc-slot2/.lake/packages/mathlib/Mathlib /opt/lefttosolve/elan/toolchains/leanprover--lean4---v4.33.1/src/lean/Init"
for n in "$@"; do last=${n##*.}; echo "### $n"
 rg -n --no-heading -A4 -e "(theorem|lemma|def|abbrev|instance) +(\S*\.)?$last\b" $ROOTS | sed 's#/opt/lefttosolve/[^ ]*/\(Mathlib\|Init\)/#\1/#' | head -${LINES_:-12}; done
