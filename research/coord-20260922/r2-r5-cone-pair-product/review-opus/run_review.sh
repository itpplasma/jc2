#!/bin/bash
# Reviewer replay. Own matrix oracle (matoracle.sage), ZvK tracker mybm_copy.py (copy of the Claim R reviewer's
# numerical code, not sirocco), GAP. Every step capped at 120 s.
cd "$(dirname "$0")"
for a in "../gap_m27.log 2 7 4,1 2,3" "../../r1-r4-weighted-product/gap_m34.log 3 4 5,6,1 2,3,4" \
         "../../r1-r4-weighted-product/gap_m25.log 2 5 1,4 2,3" "../mut_m27.log 2 7 4,1 2,3" "../mut_m34.log 3 4 5,6,1 2,3,4"; do
  echo "== matoracle $a"; timeout 120 sage matoracle.sage $a 2>&1 | tail -4; done
echo "== Thm 2, k=3, (2,3): cusps (t^2,t^3),(2t^2+1,t^3),(3t^2-2,t^3)"
timeout 120 python3 mybm_copy.py k3c23 2/7 "t^2,t^3;2*t^2+1,t^3;3*t^2-2,t^3" 2>/dev/null
timeout 120 gap -q k3.g 2>&1 | grep -v '^#I'
echo "== control c=1, (2,3): (t^2,t^3),(t^2+1,t^3)"
timeout 120 python3 mybm_copy.py same23 2/7 "t^2,t^3;t^2+1,t^3" 2>/dev/null
timeout 120 gap -q same.g 2>&1 | grep -v '^#I'
