#!/bin/sh
# Replays every GAP ZvK product test; each GAP call is under timeout 120 (inside run_zvk.sh).
for f in words_x_k2.g words_x_k1.g words_u_k2.g words_x_k2_e5.g words_x_k1_e5.g words_u_k1_e5.g words_x_k2_e3.g words_x_410.g; do
  for r in "[false]" "[true]"; do
    echo "== $f rev=$r"; ./run_zvk.sh $f 5 "$r" 2>&1 | grep "^RES"; echo "exit $?"
  done
done
