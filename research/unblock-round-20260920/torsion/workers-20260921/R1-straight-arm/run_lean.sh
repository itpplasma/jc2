#!/bin/bash
# run_lean.sh: one straight-arm basis per remaining new curve (base value 'in', near the centroid: short segments),
# run in parallel across curves so that each new type gets a clean/dirty verdict within the session. logs/lean_<tag>.log
cd "$(dirname "$0")"
one() { tag=$1; p=$2; q=$3
  { echo "### $(date -Is) crit_values $tag"; timeout 300 sage crit_values.sage "$tag" "$p" "$q" 2>&1 | grep -v '^$' | tail -1
    python3 pick_x0.py "$tag" in,nearc | while read -r re im kind mg; do
      echo "### $(date -Is) sa_basis ${tag}_lean_${kind} x0=($re,$im) $mg"
      timeout 1500 sage sa_basis.sage "${tag}_lean_${kind}" "$p" "$q" "$re" "$im" 2>&1 | grep -v '^$' | grep -v '^ *File\|^ *\^\|^ *~\|^ *\.\.\.\|Traceback' | tail -4
    done
    python3 sa_chain.py ${tag}_lean_in ${tag}_lean_nearc; echo "### done $(date -Is)"; } > logs/lean_${tag}.log 2>&1; }
while IFS='|' read -r tag p q; do
  case $tag in N59s3|N78s4|N310s5|N611s6|N511s7|N413s8|N89s9|N710s10|Z35s11|Z45s12|Z37s13|Z47s14|N411s2) one "$tag" "$p" "$q" & ;; esac
done < curves.txt
wait
