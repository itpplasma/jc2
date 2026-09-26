#!/bin/bash
# Reviewer oracle: census + own braid monodromy (analytic strands, no sirocco) + own GAP ZvK, four modes.
cd "$(dirname "$0")"
timeout 120 sage census.sage
for m in cusp ell ctl par; do
  echo "== $m"; MODE=$m timeout 120 python3 own_bm.py 0.0
  python3 -c "
import ast
L=open('own_braids_$m.txt').read().split('\n'); w=ast.literal_eval(L[0]); c=ast.literal_eval(L[1])
open('own_braids.g','w').write('words := %s;;\ncomp := %s;;\n'%(w,c))"
  timeout 120 gap -q own_zvk.g 2>&1 | grep -v "packagemanager\|RootPaths"
done
timeout 120 gap -q par_cmp.g 2>&1 | grep -v "packagemanager\|RootPaths"
