#!/bin/bash
# 2-adic valuations of u_1..u_9 over all 2860 solutions of (III) of degree 9, after the d = 7 control.
# Run directory layout: d9-padic/ (this package), all-n-structure/{padic_clusters.py,padic_clusters_d7.log},
# resource_limits.sh and lib/memory_guard.py (repository guard), mem_guard.sh (cluster skill guard).
#SBATCH -J jc2-d9-padic
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=64
#SBATCH --mem=512G
#SBATCH --time=12:00:00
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
SOLS=$HOME/jc2run/series-a-hc
$G $PY d9-padic/test_jacobian.py
$G $PY d9-padic/charpoly_padic.py 7 $SOLS/sols_d7_s1.txt.gz 20000 out7 "$SLURM_CPUS_PER_TASK" > out7.log
$G $PY d9-padic/control_d7.py out7/summary_d7_20000.json out7/charpoly_d7_g1_20000.txt.gz \
    $HOME/jc2run/series-a-d7 | tee control_d7.log
grep -q 'all controls pass: True' control_d7.log || { echo 'JC2: d = 7 control failed'; exit 65; }
date
$G $PY d9-padic/charpoly_padic.py 9 $SOLS/sols_d9_s1.txt.gz 170000 out9 "$SLURM_CPUS_PER_TASK" > out9.log
date
grep -v '^{' out9.log
