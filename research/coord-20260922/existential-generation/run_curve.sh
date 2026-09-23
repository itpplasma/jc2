#!/bin/bash
# run_curve.sh TAG "p" "q" MAXINDEX : sirocco braid monodromy (Sage) -> scan.g (GAP); logs to logs/TAG.log
TAG=$1; P=$2; Q=$3; MI=${4:-8}
mkdir -p logs
{ echo "== $TAG p=$P q=$Q maxindex=$MI"
  timeout 110 sage bm2gap.sage "$TAG" "$P" "$Q" 2>&1 | tail -2
  echo "Read(\"scan.g\"); Read(\"$TAG.g\"); t0:=Runtime(); res := Scan($MI); Report(res); Print(\"ms \", Runtime()-t0, \"\\n\"); QUIT;" > run_$TAG.g
  timeout 110 gap -q run_$TAG.g 2>&1 | grep -v "Syntax warning\|\^\|^  [a-z]\|#I"
} > logs/$TAG.log 2>&1
cat logs/$TAG.log
