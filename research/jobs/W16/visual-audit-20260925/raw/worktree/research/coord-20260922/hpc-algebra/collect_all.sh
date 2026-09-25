#!/bin/bash
# Workstation: compact status of all three campaigns on both clusters (about 30 lines).
S='source ~/jc2run/hpc-algebra/env.sh'
echo "== A (acluster): G44 cell (88,132)"
ssh acluster "$S; python3 \$HPC/A/collect.py \$RUNS/A/*; squeue -u \$USER -h -o '%j %T' | grep -E '^(Acell|jc2C)' | sort | uniq -c | head -8"
echo "== C (acluster): (2k,3k) full completion space"
ssh acluster "$S; python3 \$HPC/C/collect.py"
echo "== B (scluster): chart cells and [ALG] shapes, 100 < max deg <= 150"
ssh -J faepmac1 scluster.tugraz.at "$S; python3 \$HPC/A/collect.py \$RUNS/B/*; squeue -u \$USER -h -o '%j %T' | grep -E '^B' | sort | uniq -c | head -8"
