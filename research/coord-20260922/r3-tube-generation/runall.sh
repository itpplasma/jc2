#!/bin/bash
# usage: RHO=0.2 SCRATCH=dir runall.sh NAME MAXIDX variants...   (words.py then GAP test, j0 = 0,1,2)
SP=${SCRATCH:-/tmp}; R=${RHO:-0.2}
name=$1; mi=$2; shift 2
for v in "$@"; do for j in 0 1 2; do
  RHO=$R timeout 100 python3 words.py $name $j $v > $SP/w_$$.log 2>&1 || { echo "$name j$j $v: words.py failed"; continue; }
  (echo "MAXIDX := $mi;;"; cat ${name}_j${j}_${v}_r${R}.g test.g) > $SP/run_$$.g
  echo "== $name j0=$j variant=$v rho=$R :: $(grep '^# P' $SP/w_$$.log | sed 's/^# //' | tr '\n' ';')"
  timeout 100 gap -q $SP/run_$$.g 2>&1 | grep -v 'Syntax warning\|Unbound\|H := Group\|\^\^\^\|scratchpad\|packagemanager\|present in one\|^gens'
done; done
