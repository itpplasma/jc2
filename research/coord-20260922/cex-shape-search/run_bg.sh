#!/bin/bash
# usage: run_bg.sh L0 L1 LSTOP : layers L0..L1 of cell88, one parent branch per chunk,
# each chunk under timeout 118; parents = lines of ck/cell88_L{L-1}.jsonl.
cd "$(dirname "$0")"
L0=$1; L1=$2; LS=$3
for L in $(seq $L0 $L1); do
  n=$(wc -l < ck/cell88_L$((L-1)).jsonl)
  rm -f ck/cell88_L$L.jsonl
  for i in $(seq 0 $((n-1))); do
    timeout 118 python3 chunk.py $L $i $((i+1)) $LS >> logs/L${L}_chunks.log 2>&1
    echo "chunk $i exit $?" >> logs/L${L}_chunks.log
  done
  echo "LAYER $L parents $n children $(wc -l < ck/cell88_L$L.jsonl) timeouts $(grep -c 'exit 124' logs/L${L}_chunks.log)" >> logs/bg_summary.log
  [ "$(wc -l < ck/cell88_L$L.jsonl)" = "0" ] && break
done
echo DONE >> logs/bg_summary.log
