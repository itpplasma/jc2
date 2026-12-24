#!/bin/bash
# Independent check of the n = 4 certificate (verify_certificate.py), run from ~/jc2run/kindS-cert.
#SBATCH -J jc2-kindS-verify4
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G
#SBATCH --time=01:00:00
#SBATCH --exclude=node10,node11,node19,node20
#SBATCH -o %x-%j.log
set -eo pipefail
cd "$SLURM_SUBMIT_DIR"
export PATH=$HOME/opt/mamba/envs/jc2sage/bin:$PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
source ./resource_limits.sh || exit 64
hostname; date
./mem_guard.sh 10 $HOME/opt/mamba/envs/jc2sage/bin/python3 independent/verify_certificate.py 4 out/certificate_n4_N21.txt.gz 21
echo "exit $?"
date
