#!/bin/bash
# Independent check of the n = 4 chain with c2 free (verify_certificate.py), run from ~/jc2run/kindS-cert
# after copying the current independent/verify_certificate.py there.
# (B) mu1^21 in I + (c2): out/certificate_n4_N21.txt.gz against the c2-free conditions at c2 = 0.
# (A) c2^K in I (+ (ZERO) if set): the output of run_chain4.sbatch, e.g. sbatch --export=ALL,K=20 verify_n4_chain.sbatch.
#SBATCH -J jc2-kindS-verify4chain
#SBATCH -p compute
#SBATCH -N 1
#SBATCH --cpus-per-task=4
#SBATCH --mem=32G
#SBATCH --time=04:00:00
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
rc=0; $G $PY independent/verify_certificate.py 4 out/certificate_n4_N21.txt.gz 21 --free-c2 --zero=c2 || rc=$?
echo "exit $rc"
if [ -n "$K" ]; then
  F=out/certificate_n4_N${K}_c2_c2${ZERO:+_mod_${ZERO//,/_mod_}}.txt.gz
  rc=0; $G $PY independent/verify_certificate.py 4 "$F" "$K" --free-c2 --target=c2 ${ZERO:+--zero=$ZERO} || rc=$?
  echo "exit $rc"
fi
date
