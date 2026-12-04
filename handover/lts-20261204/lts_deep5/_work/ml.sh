#!/bin/bash
# usage: ml.sh name...  -> shows declaration lines in local Mathlib (fc-slot2)
ROOTS="/opt/lefttosolve/cache/fc-slot2/.lake/packages/mathlib/Mathlib /opt/lefttosolve/elan/toolchains/leanprover--lean4---v4.33.1/src/lean/Init /opt/lefttosolve/cache/fc-slot2/.lake/packages/batteries/Batteries"
for n in "$@"; do
  last=${n##*.}
  echo "### $n"
  rg -n --no-heading -e "^\s*(@\[[^]]*\]\s*)?(protected |private |nonrec |noncomputable )*(theorem|lemma|def|abbrev|instance|alias) +(\S*\.)?$(printf '%s' "$last" | sed 's/[.[\*^$()+?{|]/\\&/g')\b" $ROOTS | head -4
done
