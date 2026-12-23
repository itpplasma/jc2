#!/bin/bash
# (U2) per solution at d = 9: 2-adic valuations of q_j = u_j / u_1^j, j = 2..9, over all 2860 solutions of (III),
# after the d = 7 control against the exact orbit data.
# Run directory layout: d9-padic/ (this package), all-n-structure/{padic_clusters.py,padic_clusters_d7.log},
# resource_limits.sh and lib/memory_guard.py (repository guard), mem_guard.sh (cluster skill guard).
#SBATCH -J jc2-d9-ratio
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=64
#SBATCH --mem=512G
#SBATCH --time=16:00:00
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
$G $PY d9-padic/charpoly_padic.py 7 $SOLS/sols_d7_s1.txt.gz 20000 out7r "$SLURM_CPUS_PER_TASK" ratios > out7r.log
$G $PY d9-padic/control_ratio_d7.py out7r/summary_d7_20000_ratios.json | tee control_ratio_d7.log
grep -q 'all ratio controls pass: True' control_ratio_d7.log || { echo 'JC2: d = 7 ratio control failed'; exit 65; }
date
# q_9 is expected near 125000 digits (u_j at 170000 digits: 16410 + about 13700 (j - 1)); recovery needs about
# twice that. Four polynomials at a time keep the peak near 200 GiB (10 at 170000 digits peaked at 216 GiB).
$G $PY d9-padic/charpoly_padic.py 9 $SOLS/sols_d9_s1.txt.gz 340000 out9r "$SLURM_CPUS_PER_TASK" ratios 4 > out9r.log
date
grep -v '^{' out9r.log
