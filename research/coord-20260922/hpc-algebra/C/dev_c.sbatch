#!/bin/bash
#SBATCH -J jc2-devC -p compute -c 12 --mem=48G -t 00:40:00
#SBATCH -o %x-%j.out
# development run of fullspace.py on small cases (controls + first g44 k)
source ~/jc2run/hpc-algebra/env.sh
cd $RUNS/devC; rm -rf o_* l_*
python3 $HPC/C/oracle_c.py | tail -1
for sk in xk:2 xk:3 xk:4 yk:2 ymxk:2 yk:3 ymxk:3 g44:3 g44:4 g44:5 g44:6 yk1ymx:3; do
  s=${sk%:*}; k=${sk#*:}
  ( timeout 2100 python3 $HPC/C/fullspace.py $s $k 1000003 o_${s}_$k --try-timeout 300 --final-timeout 900 > l_${s}_$k.txt 2>&1 ) &
done
wait
grep -h RESULT l_*.txt
