#!/bin/bash
# Campaign A (acluster): G44 cell (88,132) chains: full cell with the square (J=0) split,
# the same without the split (control of the split), E2 sub-family, slope-4 ansatz.
# usage: bash launch.sh [CAP]      requires $RUNS/smokeA/SMOKE_PASS
source ~/jc2run/hpc-algebra/env.sh
CAP=${1:-75}
[ -f $RUNS/smokeA/SMOKE_PASS ] || { echo "smoke test not passed"; exit 1; }
bash $HPC/A/start.sh $RUNS/A/cell88 cell88 218 $CAP true
bash $HPC/A/start.sh $RUNS/A/cell88_nosq cell88 218 $CAP false
bash $HPC/A/start.sh $RUNS/A/cell88e2 cell88e2 218 $CAP true
bash $HPC/A/start.sh $RUNS/A/cell88s4 cell88s4 218 $CAP true
