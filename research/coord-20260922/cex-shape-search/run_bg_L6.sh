#!/bin/bash
# Layer-6 chunks for cell88: one parent branch per chunk, each under timeout 118.
cd "$(dirname "$0")"
for i in $(seq 0 20); do
  timeout 118 python3 chunk.py 6 $i $((i+1)) 12 >> logs/L6_chunks.log 2>&1
  echo "chunk $i exit $?" >> logs/L6_chunks.log
done
echo DONE >> logs/L6_chunks.log
