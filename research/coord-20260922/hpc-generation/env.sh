# source me: environment for the JC2 HPC generation-falsifier campaign (acluster / scluster)
export PATH=$HOME/opt/mamba/envs/jc2cas/bin:$PATH
export JC2=$HOME/proj/jc2-hpc                         # read-only cluster checkout (pull only)
export HPG=$HOME/jc2run/hpc-generation                # this directory, rsynced from the workstation
export RUNS=$HOME/jc2run/runs/hpc-generation
export PYTHONPATH=$HPG/lib
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
