#!/bin/bash
# QR3 (qr3.py): r1 and s1, e = 2, 3, d = 5, 6, both classes
cd "$(dirname "$0")"
: > qr3.log
for line in r1 s1; do for e in 2 3; do for d in 5 6; do for sg in + -; do
  timeout 400 /home/ert/code/prompts/scripts/local-cap.sh --mem 8G python3 qr3.py $line $e $d $sg show >> qr3.log 2>&1
done; done; done; done
echo done >> qr3.log
