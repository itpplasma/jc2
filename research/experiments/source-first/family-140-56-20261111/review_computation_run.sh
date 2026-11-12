#!/bin/bash
# Reviewer runs (computation lens). Each solver call is capped at 115 s. Work files go to $OUT (default: a temp dir).
# usage: review_computation_run.sh m case mode      e.g.  2 f1=0 keller | 2 f1=1 kap0 | 2 f1=0 planted | 2 f1=0,c1=0 keller
here="$(cd "$(dirname "$0")" && pwd)"; OUT=${OUT:-$(mktemp -d)}; cd "$OUT"
m=$1; c=$2; mode=$3; tag=sys_m${m}_${c//[=,]/}_$mode
timeout 115 sage "$here/review_computation_nf.sage" $m $c $mode 0 "$OUT/$tag" 2>&1 | grep -v '^$' | tail -1
/usr/bin/time -f "  M2 wall %e s" timeout 115 M2 --script $tag.m2 2>&1 | tail -2
for p in 65521 1073741789; do
  rm -f $tag.p$p.out
  /usr/bin/time -f "  msolve p=$p wall %e s" timeout 115 msolve -f ${tag}_p$p.ms -o $tag.p$p.out -g 2 -t 8 > $tag.p$p.err 2>&1
  tail -1 $tag.p$p.err; grep -m1 -i error $tag.p$p.err
  if [ -s $tag.p$p.out ]; then echo "  msolve p=$p: reduced basis is [1]: $(tail -1 $tag.p$p.out | grep -c '^\[1\]:')"
  else echo "  msolve p=$p: no result within 115 s"; fi
done
/usr/bin/time -f "  Singular wall %e s" timeout 115 Singular -q $tag.sing 2>&1 | tail -2
/usr/bin/time -f "  Maple wall %e s" timeout 115 maple -q $tag.mpl 2>&1 | tail -2
