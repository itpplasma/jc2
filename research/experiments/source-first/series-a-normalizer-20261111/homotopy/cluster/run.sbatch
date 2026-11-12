#!/bin/bash
# One degree d per job: build natively on the node, solve, summarise.
# usage: sbatch --cpus-per-task=N --mem=MG --time=T run.sbatch D SEED
#SBATCH -J series-a-hc
#SBATCH -p compute
#SBATCH -N 1
#SBATCH -o %x-%j.log
set -eo pipefail
d=$1
seed=$2
cd "$SLURM_SUBMIT_DIR"
source ./resource_limits.sh || exit 64
work=build-$SLURM_JOB_ID
mkdir -p "$work"
cd "$work"
hostname; gfortran --version | head -1; cat ../FORTNUM_REV
gfortran -O3 -march=native -fopenmp -J . -c ../fortnum/*.f90 ../src/series_a_terms.f90
gfortran -O3 -march=native -fopenmp -J . ../app/series_a_solve.f90 *.o -llapack -lblas -o series_a_solve
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
/usr/bin/time -v ./series_a_solve "$d" "$seed" "../sols_d${d}_s${seed}.txt" 2> "../time_d${d}_s${seed}.txt" || echo "series_a_solve: incomplete (exit $?)"
cd ..
"$HOME/opt/mamba/envs/jc2sage/bin/python3" analysis/summarize.py "$d" "sols_d${d}_s${seed}.txt" \
    --json "summary_d${d}_s${seed}.json" > /dev/null
gzip -f "sols_d${d}_s${seed}.txt"
sha256sum "sols_d${d}_s${seed}.txt.gz" > "sols_d${d}_s${seed}.txt.gz.sha256"
grep -E "Elapsed|Maximum resident" "time_d${d}_s${seed}.txt"
