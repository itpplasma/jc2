#!/bin/sh
# independent top-local checks (indep_top.sage), 300 s per case
while read name e M N FM GN mP mQ p K; do
  timeout 300 sage indep_top.sage $name $e $M $N "$FM" "$GN" $mP $mQ $p $K 2>&1 | grep -v '^$' || echo "$name p=$p K=$K: timeout 300 s"
done <<'CASES'
W2 2 1 0 Z-1 Z 3 2 2 4
W2 2 1 0 Z-1 Z 3 2 3 4
W2 2 1 0 Z-1 Z 3 2 0 4
T2b 3 3 1 (Z-1)^3*Z -(Z-1) 15 4 3 6
T2b 3 3 1 (Z-1)^3*Z -(Z-1) 15 4 5 6
T2b 3 3 1 (Z-1)^3*Z -(Z-1) 15 4 0 6
U81b 4 8 1 (Z-1)^8*Z -(Z-1) 44 5 2 4
U81b 4 8 1 (Z-1)^8*Z -(Z-1) 44 5 3 4
U81b 4 8 1 (Z-1)^8*Z -(Z-1) 44 5 0 4
U63b 4 6 3 (Z-1)^6*Z -(Z-1)^3 34 15 2 8
U72a0 4 7 2 (Z-1)^7 (Z-1)^2*Z 35 14 2 12
U90 4 9 0 (Z-1)^9 Z 45 4 2 28
CASES
