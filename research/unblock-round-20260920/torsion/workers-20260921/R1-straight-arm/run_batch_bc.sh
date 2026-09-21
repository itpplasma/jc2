#!/bin/bash
# run_batch_bc.sh: falsification (b) exactly collinear real base values (perturbed +-i*delta, both sides) and
# (c) non-generic no-fold curves (F4 two cusps in one fibre; H3 E6 point; H5 (3,5) point; C25 (2,5) cusp).
cd "$(dirname "$0")"
run() { echo "### $(date -Is) sa_basis $1 x0=($4,$5) $6"; timeout 600 sage sa_basis.sage "$1" "$2" "$3" "$4" "$5" 2>&1 | grep -v '^$' | grep -v '^ *File\|^ *\^\|^ *~\|^ *\.\.\.\|Traceback' | tail -4; }
{
echo "### (b) collinear: T34"
for x in -1 3/100 1; do for d in 1/1000 -1/1000 1/10000 -1/10000; do run T34_col_${x//\//d}_${d//\//d} "t^3+t^2" "9*t^4+11*t^3+3*t^2" $x $d "(b)"; done; done
echo "### (b) collinear: A1 (x0=-5, two real critical values collinear)"
for d in 1/1000 -1/1000 1/10000 -1/10000; do run A1_col_m5_${d//\//d} "t^4+t^2+t" "24*t^5+20*t^3+15*t^2" -5 $d "(b)"; done
echo "### (b) collinear: N38s1 (five real critical values)"
for x in -8 0 8; do for d in 1/1000 -1/1000; do run N38s1_col_${x//-/m}_${d//\//d} "t^3+t^2-2*t" "36*t^8+12*t^7-98*t^6+36*t^5+189*t^4+108*t^3-216*t" $x $d "(b)"; done; done
echo "### (b) collinear: N49 (four real critical values)"
for x in -3 -8/5 0; do for d in 1/1000 -1/1000; do run N49_col_${x//-/m}_${d//\//d} "t^4+t^3+t^2+t" "224*t^9+189*t^8+144*t^7+84*t^6+224*t^4+224*t^3+224*t^2+224*t" ${x} $d "(b)"; done; done
echo "### (b) collinear: N67 (three real critical values)"
for x in -2 0; do for d in 1/1000 -1/1000; do run N67_col_${x//-/m}_${d//\//d} "t^6+t^3+t^2+t" "72*t^7+72*t^6+63*t^4+128*t^3+114*t^2+72*t" $x $d "(b)"; done; done
echo "### (c) non-generic"
while IFS='|' read -r tag p q; do
  echo "### $(date -Is) crit_values $tag"; timeout 300 sage crit_values.sage "$tag" "$p" "$q" 2>&1 | grep -v '^$' | tail -1
  python3 pick_x0.py "$tag" | while read -r re im kind mg; do run "${tag}_${kind}" "$p" "$q" "$re" "$im" "$kind $mg"; done
done <<'EOC'
F4|t^4-t^2|12*t^5-10*t^3
H3|t^5+5*t^3|10*t^6+45*t^4
H5|t^5+5*t^3|5*t^7+21*t^5
C25|t^2+t^3|10*t^2+10*t^3+5*t^4+6*t^5
EOC
echo "### $(date -Is) chain test (b),(c)"
python3 sa_chain.py $(ls data/*_col_*_words.py data/F4_*_words.py data/H3_*_words.py data/H5_*_words.py data/C25_*_words.py 2>/dev/null | sed 's|data/||; s|_words.py||')
echo "### done $(date -Is)"
} >> logs/batch_bc.log 2>&1
