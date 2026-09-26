#!/bin/bash
# Reproduce the reviewer's oracle: presentations from bm.py, decisions in GAP.
cd "$(dirname "$0")"
run() { f=$1; shift; env "$@" timeout 110 python3 bm.py $ARGS $f.g > logs/bm_$f.log 2>&1; echo "$f bm exit $?"; }
ARGS="P 2 2 1" run p2_s2
ARGS="P 4 3 -2" run p4_s1
ARGS="P 4 2 1" run p4_s2
ARGS="P 5 3 -2" run p5_s1_om2 OMEGA=2.0
ARGS="P 5 2 1" run p5_s2
ARGS="Q 1" run q1
ARGS="P 4 1 24/25" run gd4
ARGS="torus 5 6" run torus56
for f in p2_s2 p4_s1 p4_s2 p5_s1_om2 p5_s2 q1; do echo "== $f"; timeout 110 gap -q $f.g check2.g 2>&1 | grep -v '^#I'; done
