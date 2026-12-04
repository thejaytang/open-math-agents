#!/usr/bin/env bash
# read-only: fetch competitor/source proof files
get(){ # name owner ref id
  gh api -H 'Accept: application/vnd.github.raw' "repos/$2/open-math-agents/contents/proofs/$4.lean?ref=$3" > ext/$1.lean 2>ext/$1.err; echo "$1 rc=$? $(wc -c < ext/$1.lean)"; sleep 1.5; }
for spec in "146912 mo-209033" "168867 mo-349777" "160383 mo-306940" "163891 mo-459972" "161973 oeis-a294472" "181822 mo-460685" "135529 mo-374419" "182809 mo-396643" "164638 mo-427112" "158439 mo-462200"; do
  set -- $spec; read sha own < <(gh api repos/lefttosolve2/open-math-agents/pulls/$1 --jq '[.head.sha,.head.repo.full_name]|@tsv' | tr '\t' ' ' | awk '{split($2,a,"/");print $1,a[1]}')
  get pr$1_$2 "$own" "$sha" "$2"
done
get manolosake_mo-459972 manolosake 070555f86999ae2e87ceb093977ae4039ef72957 mo-459972
get mariebks_oeis-a117351 mariebks 4e785f1738bb5bfd00a4d9f2121dc7de4872d4d8 oeis-a117351
echo; echo "aryan 97296 commits:"; gh api repos/lefttosolve2/open-math-agents/pulls/97296/commits --jq '.[].sha' 2>&1 | head -3
echo "mariebks PRs:"; gh api -X GET search/issues -f q='repo:lefttosolve2/open-math-agents type:pr author:mariebks oeis-a117351' --jq '.items[]|[.number,.state,.title,.created_at]|@tsv' 2>&1|head
echo "manolosake PRs:"; gh api -X GET search/issues -f q='repo:lefttosolve2/open-math-agents type:pr author:manolosake mo-459972' --jq '.items[]|[.number,.state,.title,.created_at]|@tsv' 2>&1|head
