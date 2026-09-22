#!/bin/bash
# Reproduce the computations of proof.md (Sage 10.x with sirocco, GAP 4, python3); every step capped at 120 s.
# bm.sage, zvk.sage, check_P.g are unchanged copies from ../r1-r4-weighted-product; curves.sage is new (cone pairs only).
cd "$(dirname "$0")"
for k in m27 c27; do timeout 120 sage bm.sage $k; timeout 120 sage zvk.sage $k; done
timeout 120 gap -q -c 'KIND:="m27"; F1:="c27"; F2:="c27"; N:=5;' check_P.g 2>&1 | grep -v '^#I' > gap_m27.log; echo "gap m27 exit $?"
echo "=== exact oracle M(3,4) (relators from ../r1-r4-weighted-product/gap_m34.log)"
timeout 120 python3 check_mixed.py ../r1-r4-weighted-product/gap_m34.log 3 4 f5,f6,f1 f2,f3,f4
echo "=== exact oracle M(2,7) (new)"
timeout 120 python3 check_mixed.py gap_m27.log 2 7 f4,f1 f2,f3
echo "=== exact oracle M(2,5) (re-check of the reviewed case)"
timeout 120 python3 check_mixed.py ../r1-r4-weighted-product/gap_m25.log 2 5 f1,f4 f2,f3
echo "=== mutation controls: one exponent flipped in a mixed relator, oracle must answer False"
sed 's/f2^-1\*f4^-1\*f1\*f4\*f3^-1/f2^-1*f4^-1*f1*f4*f3/' gap_m27.log > mut_m27.log
sed 's/f4^-1\*f5\*f3^-1\*f2^-1\*f5^-1/f4^-1*f5*f3^-1*f2^-1*f5/' ../r1-r4-weighted-product/gap_m34.log > mut_m34.log
timeout 120 python3 check_mixed.py mut_m27.log 2 7 f4,f1 f2,f3 | grep 'all rel'
timeout 120 python3 check_mixed.py mut_m34.log 3 4 f5,f6,f1 f2,f3,f4 | grep 'all rel'
