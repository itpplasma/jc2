#!/bin/bash
# run_batch_d.sh: mutation control (fold curve, W1's G_fold: p'=12(t-1)(t+1)(t-2), q' vanishes at +-1 only, fold at t=2)
cd "$(dirname "$0")"
{
echo "### $(date -Is) (d) fold control G_fold"
timeout 300 sage crit_values.sage G_fold "3*t^4-8*t^3-6*t^2+24*t" "12*t^5+15*t^4+40*t^3-30*t^2-180*t" 2>&1 | grep -v '^$' | tail -1
python3 pick_x0.py G_fold far,in | while read -r re im kind mg; do
  echo "### $(date -Is) sa_basis G_fold x0=($re,$im) $kind $mg"
  timeout 600 sage sa_basis.sage "G_fold_${kind}" "3*t^4-8*t^3-6*t^2+24*t" "12*t^5+15*t^4+40*t^3-30*t^2-180*t" "$re" "$im" 2>&1 | grep -v '^$' | grep -v '^ *File\|^ *\^\|^ *~\|^ *\.\.\.\|Traceback' | tail -4
done
python3 sa_chain.py G_fold_far G_fold_in
echo "### done $(date -Is)"
} >> logs/batch_d.log 2>&1
