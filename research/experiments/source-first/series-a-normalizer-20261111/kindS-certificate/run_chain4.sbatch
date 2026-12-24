#!/bin/bash
# Second kind, n = 4, q1''(0) free: exact certificate for c2^K in I (+ (ZERO) if set), the first link of the
# chain c2^K in I, mu1^21 in I + (c2) (certificate_n4_N21). K and ZERO from the environment, e.g.
# sbatch --export=ALL,K=20 run_chain4.sbatch. Run directory as in run_n4.sbatch.
#SBATCH -J jc2-kindS-chain4
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=24
#SBATCH --mem=190G
#SBATCH --time=48:00:00
#SBATCH --exclude=node10,node11,node19,node20
#SBATCH -o %x-%j.log
set -eo pipefail
cd "$SLURM_SUBMIT_DIR"
[ -n "$K" ] || exit 64
export PATH=$HOME/opt/mamba/envs/jc2sage/bin:$PATH
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK OPENBLAS_NUM_THREADS=$SLURM_CPUS_PER_TASK MPLBACKEND=Agg
source ./resource_limits.sh || exit 64
hostname; date
PY=$HOME/opt/mamba/envs/jc2sage/bin/python3
G="./mem_guard.sh $(( SLURM_CPUS_PER_TASK * 118 / 10 ))"
$G $PY kindS-certificate/kindS_certificate.py 4 "$K" out --free-c2 --target=c2 ${ZERO:+--zero=$ZERO}
date
