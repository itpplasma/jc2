#!/bin/bash
# Reproduce the k = 3 oracle of proof.md (Sage 10.x + sirocco, GAP 4); every step capped at 120 s (~1 min total).
# bm.sage, zvk.sage: unchanged copies from ../r1-r4-weighted-product. curves.sage adapted (k-unions + triple points).
cd "$(dirname "$0")"
for k in u3 u3b; do echo "=== census $k"; timeout 120 sage curves.sage $k; done
for k in u3 u3b cA nB cC nB2 cC2; do timeout 120 sage bm.sage $k; timeout 120 sage zvk.sage $k; done
echo "=== u3, second projection (x,y)->(x+y/7,y)"; timeout 120 sage bm.sage u3 1/7; timeout 120 sage zvk.sage u3_c1o7
g3() { timeout 120 gap -q -c "KIND:=\"$1\"; FS:=$2; N:=5;" check3.g 2>&1 | grep -v '^#I' > gap_$1.log; echo "gap $1 exit $?"; }
g3 u3 '["cA","nB","cC"]'; g3 u3_c1o7 '["cA","nB","cC"]'; g3 u3b '["cA","nB2","cC2"]'
for k in u3 u3_c1o7 u3b; do echo "=== GAP $k"; cat gap_$k.log; done
echo "=== exact Burau word oracle"
timeout 120 sage burau_check.sage gap_u3.log "f1,f6:T" "f2:Z" "f3,f4:T"
timeout 120 sage burau_check.sage gap_u3_c1o7.log "f2,f4:T" "f1:Z" "f7,f9:T"
timeout 120 sage burau_check.sage gap_u3b.log "f1,f6:T" "f2:Z" "f3,f4:T"
echo "=== mutation control (one exponent flipped in mixed relator 12 of u3): must print False"
sed 's/f6^2\*f4\*f2\*f6^-1\*f3/f6^2*f4*f2^-1*f6^-1*f3/' gap_u3.log > mut_u3.log
timeout 120 sage burau_check.sage mut_u3.log "f1,f6:T" "f2:Z" "f3,f4:T" | grep ALL
