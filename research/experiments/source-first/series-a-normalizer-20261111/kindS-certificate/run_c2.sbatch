#!/bin/bash
# Second kind with c2 = q1''(0)/2 free: n = 1, 2 (reproduction) and n = 3, scanning N upward until mu1^N lies in
# the ideal mod p, then the exact certificate. Run directory layout as in run_n4.sbatch.
#SBATCH -J jc2-kindS-c2
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=24
#SBATCH --mem=190G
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
$G $PY kindS-certificate/kindS_certificate.py 1 6 out --free-c2
$G $PY kindS-certificate/kindS_certificate.py 2 12 out --free-c2
for N in $(seq 16 28); do
  $G $PY kindS-certificate/kindS_certificate.py 3 $N out --free-c2 | tee step.out
  grep -q "verified exactly over ZZ: True" step.out && break
  grep -q "in I mod p: False" step.out || exit 66
done
date
