#!/bin/bash
# run_batch_a.sh: falsification (a) -- straight-arm bases of 23 curves from 6 base values each (far, inside hull,
# near a cusp value, near a node value, nearly collinear +/-), then the chain test.  Output: logs/batch_a.log
cd "$(dirname "$0")"
{
while IFS='|' read -r tag p q; do
  echo "### $(date -Is) crit_values $tag"; timeout 300 sage crit_values.sage "$tag" "$p" "$q" 2>&1 | grep -v '^$' | tail -1
  python3 pick_x0.py "$tag" | while read -r re im kind mg; do
    echo "### $(date -Is) sa_basis $tag x0=($re,$im) $kind $mg"
    timeout 600 sage sa_basis.sage "${tag}_${kind}" "$p" "$q" "$re" "$im" 2>&1 | grep -v '^$' | grep -v '^ *File\|^ *\^\|^ *~\|^ *\.\.\.\|Traceback' | tail -4
  done
done < curves.txt
echo "### $(date -Is) chain test"
tags=$(ls data/*_words.py | sed 's|data/||; s|_words.py||' | grep -v '^A1_m4_3$')
python3 sa_chain.py $tags
echo "### done $(date -Is)"
} >> logs/batch_a.log 2>&1
