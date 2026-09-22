#!/bin/bash
# Reproduce every computation of proof.md; each step is capped at 120 s. Log: computations.log
cd "$(dirname "$0")"
for k in gen gen2; do
  echo "=== $k"; timeout 120 sage curves.sage $k
  timeout 120 sage bm.sage $k; timeout 120 sage zvk.sage $k
  timeout 120 gap -q -c "KIND:=\"$k\";" check_G.g 2>&1 | grep -v '^#I'
  timeout 120 python3 search.py $k 4,1,1,1,1
done
echo "=== gen, second projection (x,y)->(x+y/7,y): 6 strands"
timeout 120 sage bm.sage gen 1/7; timeout 120 sage zvk.sage gen_c1o7
timeout 120 gap -q -c 'KIND:="gen_c1o7";' check_G.g 2>&1 | grep -v '^#I'
