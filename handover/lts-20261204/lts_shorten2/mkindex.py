#!/usr/bin/env python3
"""Build a full-name declaration index (read-only scan) of local Mathlib/batteries/aesop/core. Writes work/index.txt"""
import re, os, sys
ROOTS=["/opt/lefttosolve/cache/fc-slot2/.lake/packages/mathlib/Mathlib",
"/opt/lefttosolve/cache/fc-slot2/.lake/packages/batteries/Batteries",
"/opt/lefttosolve/cache/fc-slot2/.lake/packages/aesop/Aesop",
"/opt/lefttosolve/elan/toolchains/leanprover--lean4---v4.33.1/src/lean/Init",
"/opt/lefttosolve/elan/toolchains/leanprover--lean4---v4.33.1/src/lean/Std",
"/opt/lefttosolve/elan/toolchains/leanprover--lean4---v4.33.1/src/lean/Lean"]
DECL=re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:protected|private|noncomputable|nonrec|unsafe|partial|scoped)\s+)*(theorem|lemma|def|abbrev|class|structure|inductive|instance|alias|opaque|axiom|irreducible_def)\s+([^\s:({\[]+)")
NS=re.compile(r"^\s*namespace\s+(\S+)"); SEC=re.compile(r"^\s*section(?:\s+(\S+))?\s*$"); END=re.compile(r"^\s*end(?:\s+(\S+))?\s*$")
out=set()
for root in ROOTS:
  for dp,_,fs in os.walk(root):
    for f in fs:
      if not f.endswith(".lean"): continue
      stack=[]; incom=0
      for line in open(os.path.join(dp,f),encoding="utf-8",errors="replace"):
        # crude block comment skipping
        s=line
        if incom:
            if "-/" in s: incom=0
            continue
        if s.lstrip().startswith("/-") and "-/" not in s: incom=1; continue
        m=NS.match(s)
        if m: stack.append(("ns",m.group(1))); continue
        m=SEC.match(s)
        if m: stack.append(("sec",m.group(1))); continue
        m=END.match(s)
        if m:
            if stack: stack.pop()
            continue
        m=DECL.match(s)
        if m:
            kind,name=m.groups()
            if kind=="instance" and name.startswith(("[","(")): continue
            prot = "protected" in s.split(kind)[0]
            ns=".".join(n for t,n in stack if t=="ns" and n)
            if name.startswith("_root_."): full=name[7:]
            else: full=(ns+"."+name) if ns else name
            out.add(full)
            if kind in("structure","class","inductive"): out.add(full+".mk")
open("work/index.txt","w").write("\n".join(sorted(out)))
print(len(out))
