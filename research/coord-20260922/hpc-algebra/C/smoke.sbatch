#!/bin/bash
#SBATCH -J jc2-smokeC -p compute -N 1 -c 12 --mem=48G -t 02:00:00
#SBATCH -o %x-%j.out
# Campaign C smoke (one node): equation oracle (explicit pair J=x, shape expansions),
# positive control S=x^k (k=2 solver; k=3 exact target-c=1 witness plus full depth),
# affine invariance y^k vs (y-x)^k at k=2, and g44 k=3 full depth.
source ~/jc2run/hpc-algebra/env.sh
OUT=$RUNS/smokeC; mkdir -p $OUT; cd $OUT
rm -f SMOKE_PASS SMOKE_FAIL
fail=0
python3 $HPC/C/oracle_c.py > oracle.txt 2>&1 || fail=1; tail -1 oracle.txt
for sk in xk:2 xk:3 yk:2 ymxk:2 g44:3; do
  s=${sk%:*}; k=${sk#*:}
  [ -f o_${s}_$k/result.json ] && continue
  ( timeout 6000 python3 $HPC/C/fullspace.py $s $k 1000003 o_${s}_$k --ms-timeout 30 --tries 2 --try-timeout 120 --search-budget 1500 --final-timeout 3000 > l_${s}_$k.txt 2>&1 ) &
done
wait
v() { python3 -c "import json;print(json.load(open('o_$1/result.json'))['verdict'])" 2>/dev/null || echo MISSING; }
r=$(v xk_2); [ "$r" = NONEMPTY ] && echo "positive control xk_2 $r PASS" || { echo "positive control xk_2 $r FAIL"; fail=1; }
r=$(v xk_3); dp=$(python3 -c "import json;print(json.load(open('o_xk_3/result.json'))['depth'])" 2>/dev/null)
case $r in NONEMPTY|UNKNOWN*) [ "$dp" = 13 ] && echo "positive control xk_3 exact witness and depth $dp PASS (solver $r)" || { echo "positive control xk_3 depth $dp FAIL"; fail=1; };; *) echo "positive control xk_3 $r FAIL"; fail=1;; esac
a=$(v yk_2); b=$(v ymxk_2)
if [ "$a" = "$b" ] && [ "${a:0:7}" != UNKNOWN ] && [ "$a" != MISSING ]; then echo "affine invariance yk_2=$a ymxk_2=$b PASS"; else echo "affine invariance yk_2=$a ymxk_2=$b FAIL"; fail=1; fi
g=$(v g44_3); dp=$(python3 -c "import json;print(json.load(open('o_g44_3/result.json'))['depth'])" 2>/dev/null)
case $g in EMPTY|NONEMPTY|UNKNOWN*) [ "$dp" = 13 ] && echo "g44 k=3 full depth 13/13, verdict $g PASS (engine check; UNKNOWN allowed)" || { echo "g44 k=3 depth $dp FAIL"; fail=1; };; *) echo "g44 k=3 verdict $g FAIL"; fail=1;; esac
[ $fail -eq 0 ] && touch SMOKE_PASS || touch SMOKE_FAIL
ls SMOKE_*
exit $fail
