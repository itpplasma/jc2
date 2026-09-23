#!/bin/bash
# k1_sample.sh: one-unibranch-point curves (E6 or A2 at t=0, plus folds and nodes); prints the simplified
# complement group of each (bm2gap.sage + pres.g).  Each step is capped by timeout.
SP=${SP:-/tmp}
while IFS='|' read T P Q; do
  timeout 100 sage bm2gap.sage $T "$P" "$Q" > logs/$T.sage.log 2>&1 || { echo "$T sage-timeout"; continue; }
  echo "Read(\"$T.g\"); Read(\"pres.g\"); ShowPres(); QUIT;" > $SP/p_$T.g
  echo "$T | $(tail -1 logs/$T.sage.log) | $(timeout 60 gap -q $SP/p_$T.g 2>&1 | grep -v '#I' | head -1 | cut -c1-70)"
done
