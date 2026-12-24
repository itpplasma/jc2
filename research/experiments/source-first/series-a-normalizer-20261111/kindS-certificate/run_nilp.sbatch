#!/bin/bash
# Evidence modulo p for the certificate chain (nilpotency_modp.py): n = 3 control, then n = 4, both with
# q1''(0) free. Run directory as in run_n4.sbatch.
#SBATCH -J jc2-kindS-nilp
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=2
#SBATCH --mem=16G
#SBATCH --time=12:00:00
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
$G $PY kindS-certificate/nilpotency_modp.py 3 2147483629 60 3600 c2 --free-c2
$G $PY kindS-certificate/nilpotency_modp.py 4 2147483629 60 40000 c5,c2 --free-c2
date
