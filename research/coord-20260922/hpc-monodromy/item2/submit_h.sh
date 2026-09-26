#!/bin/bash
# Submit every line of jobs_h.txt as one array element with its own memory request.
cd /home/ert/jc2-hpc-mono/item2
n=0; while read MU R TYPE MEM; do sbatch --parsable --mem=$MEM --array=$n run_h.sh; n=$((n+1)); done < jobs_h.txt
