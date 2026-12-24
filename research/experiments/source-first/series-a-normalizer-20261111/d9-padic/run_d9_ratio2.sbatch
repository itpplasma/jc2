#!/bin/bash
# (U2) per solution at d = 9, q_4..q_9 (q_2, q_3 done in job 4589139, whose q_4..q_9 overflowed PARI's bestappr).
# Rational recovery now by reconstruction modulo a prime power. Both d = 7 controls run first and fail closed:
# coordinates against msolve's eliminant and orbit data, ratios against the orbit data.
# Run directory layout as in run_d9_ratio.sbatch, plus ~/jc2run/series-a-d7 (msolve data) for control_d7.py.
#SBATCH -J jc2-d9-ratio2
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=64
#SBATCH --mem=512G
#SBATCH --time=16:00:00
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
SOLS=$HOME/jc2run/series-a-hc
$G $PY d9-padic/test_jacobian.py
$G $PY d9-padic/charpoly_padic.py 7 $SOLS/sols_d7_s1.txt.gz 20000 out7b "$SLURM_CPUS_PER_TASK" > out7b.log
$G $PY d9-padic/control_d7.py out7b/summary_d7_20000.json out7b/charpoly_d7_g1_20000.txt.gz \
    $HOME/jc2run/series-a-d7 | tee control_d7b.log
grep -q 'all controls pass: True' control_d7b.log || { echo 'JC2: d = 7 control failed'; exit 65; }
$G $PY d9-padic/charpoly_padic.py 7 $SOLS/sols_d7_s1.txt.gz 20000 out7rb "$SLURM_CPUS_PER_TASK" ratios > out7rb.log
$G $PY d9-padic/control_ratio_d7.py out7rb/summary_d7_20000_ratios.json | tee control_ratio_d7b.log
grep -q 'all ratio controls pass: True' control_ratio_d7b.log || { echo 'JC2: d = 7 ratio control failed'; exit 65; }
date
$G $PY d9-padic/charpoly_padic.py 9 $SOLS/sols_d9_s1.txt.gz 340000 out9r2 "$SLURM_CPUS_PER_TASK" ratios 6 4 > out9r2.log
date
grep -v '^{' out9r2.log
