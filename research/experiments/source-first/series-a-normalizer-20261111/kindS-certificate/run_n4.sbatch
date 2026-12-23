#!/bin/bash
# Second kind, n = 4: negative control mu1^20 (mod p only) and exact certificate for mu1^21 over QQ.
# Run directory layout: kindS_weighted.py, kindS-certificate/ (this package), resource_limits.sh,
# lib/memory_guard.py (repository guard), mem_guard.sh (cluster skill guard).
#SBATCH -J jc2-kindS-n4
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=8
#SBATCH --mem=64G
#SBATCH --time=48:00:00
#SBATCH --exclude=node10,node11
#SBATCH -o %x-%j.log
set -eo pipefail
cd "$SLURM_SUBMIT_DIR"
export PATH=$HOME/opt/mamba/envs/jc2sage/bin:$PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
source ./resource_limits.sh || exit 64
hostname; date
PY=$HOME/opt/mamba/envs/jc2sage/bin/python3
G="./mem_guard.sh $(( SLURM_CPUS_PER_TASK * 118 / 10 ))"
$G $PY kindS-certificate/kindS_certificate.py 3 14 out
$G $PY kindS-certificate/kindS_certificate.py 4 20 out
$G $PY kindS-certificate/kindS_certificate.py 4 21 out
date
