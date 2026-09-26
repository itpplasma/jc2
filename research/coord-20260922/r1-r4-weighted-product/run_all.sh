#!/bin/bash
# Reproduce every computation of proof.md (Sage 10.9 with sirocco, GAP 4, python3); each step capped at 120 s.
cd "$(dirname "$0")"
gp() { timeout 120 gap -q -c "KIND:=\"$1\"; F1:=\"$2\"; F2:=\"$3\"; N:=6;" check_P.g 2>&1 | grep -v '^#I' > gap_$1.log; echo "gap $1 exit $?"; }
for k in a4n a4n2 a4a4 b4n m23 m25 m34 par; do echo "=== census $k"; timeout 120 sage curves.sage $k; done
for k in a4n a4n2 a4a4 b4n m23 m25 m34 a4 a4b n25 n25b b4 n34 c23 c25 c34; do
  timeout 120 sage bm.sage $k; timeout 120 sage zvk.sage $k; done
echo "=== b4n, second projection (x,y)->(x+y/7,y): 8 strands"
timeout 120 sage bm.sage b4n 1/7; timeout 120 sage zvk.sage b4n_c1o7
gp a4n a4 n25; gp a4n2 a4 n25b; gp a4a4 a4 a4b; gp b4n b4 n34; gp b4n_c1o7 b4 n34
gp m23 c23 c23; gp m25 c25 c25; gp m34 c34 c34
for k in a4n a4n2 a4a4 b4n b4n_c1o7 m23 m25 m34; do echo "=== GAP $k"; cat gap_$k.log; done
for k in a4a4 m25; do echo "=== exact word check $k"; timeout 120 python3 check_words.py gap_$k.log; done
