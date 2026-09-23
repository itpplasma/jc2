#!/bin/bash
# usage: run_bg2.sh FAMILY L0 L1 LSTOP [PER]: layers L0..L1, PER parents per job (timeout 118 each)
cd "$(dirname "$0")"
F=$1; L0=$2; L1=$3; LS=$4; PER=${5:-1}
for L in $(seq $L0 $L1); do
  if [ $L -eq 0 ]; then n=1; else n=$(wc -l < ck2/${F}_L$((L-1)).jsonl); fi
  rm -f ck2/${F}_L$L.jsonl
  for i in $(seq 0 $PER $((n-1))); do
    timeout 118 python3 chunk2.py $F $L $i $((i+PER)) $LS >> logs/${F}_L${L}.log 2>&1
    echo "job $i exit $?" >> logs/${F}_L${L}.log
  done
  echo "$F LAYER $L parents $n children $(wc -l < ck2/${F}_L$L.jsonl) timeouts $(grep -c 'exit 124' logs/${F}_L${L}.log) $(date +%T)" >> logs/bg2_summary.log
  [ "$(wc -l < ck2/${F}_L$L.jsonl)" = "0" ] && break
done
echo "$F DONE" >> logs/bg2_summary.log
