#!/usr/bin/env bash
get(){ for t in 1 2 3; do gh api -H 'Accept: application/vnd.github.raw' "repos/$2/open-math-agents/contents/proofs/$4.lean?ref=$3" > ext/$1.lean 2>ext/$1.err && { echo "$1 ok $(wc -c < ext/$1.lean)"; sleep 2; return; }; echo "$1 fail t$t"; sleep 45; done; }
for spec in "168867 mo-349777" "160383 mo-306940" "164638 mo-427112" "158439 mo-462200"; do
  set -- $spec; x=$(gh api repos/lefttosolve2/open-math-agents/pulls/$1 --jq '[.head.sha,.head.repo.full_name]|@tsv'); sha=${x%%$'\t'*}; own=${x#*$'\t'}; own=${own%%/*}
  get pr$1_$2 "$own" "$sha" "$2"
done
get mariebks_oeis-a117351 mariebks 4e785f1738bb5bfd00a4d9f2121dc7de4872d4d8 oeis-a117351
get aryan97296_mo-209033 Aryan-Poonacha a56d8c9b5f450fc120e763c7a0efa89aa188c690 mo-209033
