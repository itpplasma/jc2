#!/bin/bash
# class-specific quadratic-relation tests (qr2.py), d = 5, 6
cd "$(dirname "$0")"
: > qr2.log
for cfg in "r1 2" "r1 4" "r2 2" "r2 4" "r3 2" "r3 4" "s1 2" "s1 4" "s2 1" "s2 2" "m1 2" "m1 4"; do
  for d in 5 6; do
    timeout 600 /home/ert/code/prompts/scripts/local-cap.sh --mem 8G python3 qr2.py $cfg $d >> qr2.log 2>&1
  done
done
echo done >> qr2.log
