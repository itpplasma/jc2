#!/bin/bash
# campaign A array element: python3 task.py RUNDIR L TASK NTASK (resumable)
source ~/jc2run/hpc-algebra/env.sh
python3 $HPC/A/task.py "$RUNDIR" "$L" "$SLURM_ARRAY_TASK_ID" "$NT"
rc=$?; [[ "$TMPDIR" == /tmp/jc2_* ]] && rm -rf "$TMPDIR"; exit $rc
