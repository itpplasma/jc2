#!/bin/sh
# independent top-local checks with the free top modulus c of types (7,2)a and (5,4)a as an unknown
while read name e M N FM GN mP mQ p K; do
  timeout 300 sage indep_top.sage $name $e $M $N "$FM" "$GN" $mP $mQ $p $K 2>&1 | grep -v '^$' || echo "$name p=$p K=$K: timeout 300 s"
done <<'CASES'
W2 2 1 0 Z-1 Z 3 2 2 4
U72a0 4 7 2 (Z-1)^7 (Z-1)^2*Z 35 14 2 12
U72ac 4 7 2 (Z-1)^7 (Z-1)^2*(Z+c) 35 14 2 12
U72ac 4 7 2 (Z-1)^7 (Z-1)^2*(Z+c) 35 14 2 16
U54ac 4 5 4 (Z-1)^5 (Z-1)^4*(Z+c) 25 24 2 8
CASES
