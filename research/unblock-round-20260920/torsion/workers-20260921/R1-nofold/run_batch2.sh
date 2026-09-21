#!/bin/bash
cd "$(dirname "$0")"
run() { echo "### $(date -Is) sage nofold_bm.sage $1 \"$2\" \"$3\""; timeout 900 sage nofold_bm.sage "$1" "$2" "$3" 2>&1 | grep -v '^$'; }
{ run H1 "t^4+4*t" "6*t^7-7*t^6-42*t^5-21*t^4-14*t^3-105*t^2-126*t"
  run H3 "t^5+5*t^3" "10*t^6+45*t^4"; echo "### done $(date -Is)"; } > batch_bm2.log 2>&1
