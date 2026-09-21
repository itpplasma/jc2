#!/bin/bash
# run_batch.sh: braid monodromy extraction for the candidate curves (receipt appended to batch_bm.log)
cd "$(dirname "$0")"
run() { echo "### $(date -Is) sage nofold_bm.sage $1 \"$2\" \"$3\""; timeout 900 sage nofold_bm.sage "$1" "$2" "$3" 2>&1 | grep -v '^$'; }
{
run A1 "t^4+t^2+t" "24*t^5+20*t^3+15*t^2"
run A2 "t^4+2*t^2+t" "24*t^5+40*t^3+15*t^2"
run A3 "t^4-t^2+t" "24*t^5-20*t^3+15*t^2"
run D7 "t^4+t" "80*t^7+112*t^5+175*t^4+70*t^2+140*t"
run E5 "t^5+t^2+t" "5*t^6+4*t^3+3*t^2"
run F4 "t^4-t^2" "12*t^5-10*t^3"
run G_fold "3*t^4-8*t^3-6*t^2+24*t" "12*t^5+15*t^4+40*t^3-30*t^2-180*t"
run deep414 "t^4+t" "t^14+7/2*t^11+35/8*t^8+35/16*t^5+35/64*t^2"
} > batch_bm.log 2>&1
echo "### done $(date -Is)" >> batch_bm.log
