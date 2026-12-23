#!/bin/sh
# QQ top-local checks at the depths where the p | e case is a unit ideal (300 s per case)
while read name e M N FM GN mP mQ Ks; do
  timeout 300 sage toplocal_qq.sage $name $e $M $N "$FM" "$GN" $mP $mQ $Ks 2>&1 | grep -v '^$' || echo "$name QQ: no output (timeout 300 s)"
done <<'CASES'
W2 2 1 0 Z-1 Z 3 2 4,8
T2b 3 3 1 (Z-1)^3*Z -(Z-1) 15 4 6,8
U81b 4 8 1 (Z-1)^8*Z -(Z-1) 44 5 4,6
U63b 4 6 3 (Z-1)^6*Z -(Z-1)^3 34 15 8
U72a0 4 7 2 (Z-1)^7 (Z-1)^2*Z 35 14 12
T1 3 4 0 (Z-1)^4 Z 16 3 9
CASES
