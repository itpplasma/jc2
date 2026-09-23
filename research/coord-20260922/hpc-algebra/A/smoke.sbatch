#!/bin/bash
#SBATCH -J jc2-smokeA -p compute -N 1 -c 8 --mem=32G -t 03:00:00
#SBATCH -o %x-%j.out
# Campaign A/B smoke test (one node): behavioural oracle, engine controls with known
# verdicts (square split + msolve ON), regression of the cell88 layer table without
# split/msolve: identical branch counts to the original in-memory engine (tree.py) on
# cell88 layers 0..6 in the same variable context,
# first layers of every campaign family.  Writes $OUT/SMOKE_{PASS,FAIL}.
source ~/jc2run/hpc-algebra/env.sh
OUT=${OUT:-$RUNS/smokeA}; rm -rf $OUT; mkdir -p $OUT; cd $OUT
fail=0
timeout 1200 python3 $HPC/lib/oracle_hpc.py > oracle.txt 2>&1 || fail=1
tail -1 oracle.txt
declare -A WANT=( [ctl_posB_x3_x1]=NONEMPTY [ctl_posA_x4_x2]=NONEMPTY [ctl_posD_x6_x3]=NONEMPTY
  [ctl_posE_x8_x4]=NONEMPTY [ctl_negC_x5_x2]=EMPTY [ctl_posF_x6_x4]=EMPTY
  [ctl_neg_6_9_xy2]=EMPTY [ctl_neg_6_9_x2y]=EMPTY )
for f in "${!WANT[@]}"; do
  ( timeout 1800 python3 $HPC/lib/runner.py $f ck_$f --ms-timeout 300 > log_$f.txt 2>&1 ) &
done
( timeout 3000 python3 $HPC/lib/regression.py 6 > regression.txt 2>&1 ) &
for f in ${FAMS:-cell88 cell88e2 cell88s4 c48 c45 c42 h_72_108_8_28}; do
  ( timeout 3000 python3 $HPC/lib/runner.py $f ck_fam_$f ${FAM_ARGS:---lend 4} > log_fam_$f.txt 2>&1 ) &
done
wait
for f in "${!WANT[@]}"; do
  v=$(python3 -c "import json;r=json.load(open('ck_$f/result.json'));v=r.get('verdict');print('NONEMPTY' if isinstance(v,dict) and v.get('NONEMPTY') else ('EMPTY' if v=='EMPTY' or (isinstance(v,dict) and set(v)=={'EMPTY'}) else 'OTHER:'+str(v)))" 2>/dev/null)
  if [ "$v" = "${WANT[$f]}" ]; then echo "control $f $v PASS"; else echo "control $f got=$v want=${WANT[$f]} FAIL"; fail=1; fi
done
grep -v "^L " regression.txt | tail -4
grep -q "REGRESSION PASS" regression.txt || fail=1
for f in ${FAMS:-cell88 cell88e2 cell88s4 c48 c45 c42 h_72_108_8_28}; do
  if grep -q '"status": "REACHED_LEND"' ck_fam_$f/result.json 2>/dev/null; then echo "family $f ${FAM_ARGS:---lend 4} $(python3 -c "import json;print([json.loads(l)['children'] for l in open('ck_fam_$f/summary.jsonl')])") PASS"; else echo "family $f FAIL"; fail=1; fi
done
[ $fail -eq 0 ] && touch SMOKE_PASS || touch SMOKE_FAIL
ls SMOKE_*
