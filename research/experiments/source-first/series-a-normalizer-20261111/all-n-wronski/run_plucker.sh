#!/bin/bash
# runs plucker.py for all sets, d = 4..6, both classes, one process per (set, d, class); output to plucker.log
cd "$(dirname "$0")"
: > plucker.log
for set in "$@"; do
  for d in 4 5 6; do
    for sg in + -; do
      timeout 400 /home/ert/code/prompts/scripts/local-cap.sh --mem 8G python3 plucker.py $set $d $d $sg 2>&1 | grep -v '^time' >> plucker.log
    done
  done
done
echo done >> plucker.log
