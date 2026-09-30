# source me: environment for all JC2 HPC algebra campaigns (acluster / scluster)
export PATH=$HOME/opt/mamba/envs/jc2cas/bin:$PATH
export JC2=$HOME/proj/jc2-hpc                         # read-only cluster checkout (pull only)
export HPC=$HOME/jc2run/hpc-algebra                   # this directory, rsynced from the workstation
export RUNS=$HOME/jc2run/runs
export PYTHONPATH=$HPC/lib:$JC2/research/coord-20260922/cex-shape-search:$JC2/research/coord-20260922/cas-2k3k-cascade
export MSOLVE_THREADS=${SLURM_CPUS_PER_TASK:-1}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export PYTHONUNBUFFERED=1
if [ -n "$SLURM_JOB_ID" ] && [ -d /tmp ]; then
  export TMPDIR=/tmp/jc2_${SLURM_JOB_ID}_${SLURM_ARRAY_TASK_ID:-0}; mkdir -p $TMPDIR
fi

# Fail closed if the site does not enforce the requested memory.
source "$(dirname "${BASH_SOURCE[0]}")/resource_limits.sh" || exit 64
