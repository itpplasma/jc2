#!/bin/bash
# Reproduce every computation of proof.md; each step is capped at 120 s.
cd "$(dirname "$0")"
for k in gen gen2 cusp deg1 tan23; do
  echo "=== $k"; timeout 120 sage curves.sage $k
  timeout 120 sage bm.sage $k; timeout 120 sage zvk.sage $k
  timeout 120 gap -q -c "KIND:=\"$k\";" check_G.g 2>&1 | grep -v '^#I'
done
echo "=== gen, second projection (x,y)->(x+y/7,y): 9 strands"
timeout 120 sage bm.sage gen 1/7; timeout 120 sage zvk.sage gen_c1o7
timeout 120 gap -q -c 'KIND:="gen_c1o7";' check_G.g 2>&1 | grep -v '^#I'
