#!/bin/bash
# run_lean2.sh: hand-picked base values for the two curves whose picker points failed (N413s8: 'in' dirty, 'nearc' on a wall;
# N89s9: picker points on walls): N413s8 from 30+20i and -3+7i; N89s9 from a generic point outside the hull.
cd "$(dirname "$0")"
one() { tag=$1; p=$2; q=$3; re=$4; im=$5
  { echo "### $(date -Is) sa_basis $tag x0=($re,$im)"; timeout 2400 sage sa_basis.sage "$tag" "$p" "$q" "$re" "$im" 2>&1 | grep -v '^$' | grep -v '^ *File\|^ *\^\|^ *~\|^ *\.\.\.\|Traceback' | tail -4; python3 sa_chain.py $tag; echo "### done $(date -Is)"; } > logs/lean2_${tag}.log 2>&1; }
one N413s8_g1 "t^4-t^2-2*t" "1260*t^13+420*t^12+630*t^11-2079*t^10-2240*t^9-2205*t^8-720*t^7+3780*t^6+1008*t^5-1890*t^4+5040*t^2+5040*t" 30 20 &
one N413s8_g2 "t^4-t^2-2*t" "1260*t^13+420*t^12+630*t^11-2079*t^10-2240*t^9-2205*t^8-720*t^7+3780*t^6+1008*t^5-1890*t^4+5040*t^2+5040*t" -3 7 &
one N89s9_g1 "t^8+3*t^7-2*t^6-2*t^5-t^4-t^3+t^2" "2240*t^9+11095*t^8+9120*t^7-13160*t^6-10976*t^5-6370*t^4-2800*t^3+4480*t^2" 3 5 &
wait
