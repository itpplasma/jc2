#!/bin/bash
# Second kind with c2 free, evidence modulo p only (Singular std, weighted order, degree bound 2N):
# control n = 3 (exact certificate needs N = 19), then n = 4 up to N = 30. Run directory as in run_n4.sbatch.
#SBATCH -J jc2-kindS-c2p
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=16
#SBATCH --mem=120G
#SBATCH --time=24:00:00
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
$G $PY kindS_weighted.py 3 20 std 3600 2147483629 --free-c2
$G $PY kindS_weighted.py 4 30 std 80000 2147483629 --free-c2
date
