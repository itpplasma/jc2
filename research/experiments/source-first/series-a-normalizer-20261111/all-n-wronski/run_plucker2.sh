#!/bin/bash
# second part of the Pluecker runs (P4 reduced, P5, P2+, P1+), d = 5, 6, appended to plucker.log
cd "$(dirname "$0")"
for set in "$@"; do
  for d in 5 6; do
    for sg in + -; do
      timeout 600 /home/ert/code/prompts/scripts/local-cap.sh --mem 8G python3 plucker.py $set $d $d $sg 2>&1 | grep -v '^time' >> plucker.log
    done
  done
done
echo done >> plucker.log
