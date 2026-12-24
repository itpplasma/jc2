#!/bin/bash
# Second kind with c2 free, n = 4 over QQ with Singular (mod p: least N = 27, job 4589207).
# MODE=std: control n = 3 (certificate N = 19), then std with degree bound 2N = 54.
# MODE=modstd: modStd (exactness 1, full standard basis, parallel over primes).
# Run directory as in run_n4.sbatch.
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --time=48:00:00
#SBATCH --exclude=node10,node11,node19,node20
#SBATCH -o %x-%j.log
set -eo pipefail
cd "$SLURM_SUBMIT_DIR"
export PATH=$HOME/opt/mamba/envs/jc2sage/bin:$PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
source ./resource_limits.sh || exit 64
hostname; date
PY=$HOME/opt/mamba/envs/jc2sage/bin/python3
G="./mem_guard.sh $(( SLURM_CPUS_PER_TASK * 118 / 10 ))"
if [ "$MODE" = std ]; then
  $G $PY kindS_weighted.py 3 19 std 3600 0 --free-c2
  $G $PY kindS_weighted.py 4 27 std 165000 0 --free-c2
else
  $G $PY kindS_weighted.py 4 27 modstd 165000 0 --free-c2
fi
date
