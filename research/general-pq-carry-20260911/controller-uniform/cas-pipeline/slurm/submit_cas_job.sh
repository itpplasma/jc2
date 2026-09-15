#!/usr/bin/env bash
# Submit a generic computer-algebra job (python-flint / Singular in the
# "cas" micromamba env) to acluster or scluster through sbatch. Sibling of
# submit_msolve.sh with the same conventions (jc2-* job names, cas env by
# full micromamba path, explicit --time and --mem, jc2-scratch layout).
#
# Usage:
#   submit_cas_job.sh CLUSTER BUNDLE.tar.gz THREADS TIME MEM "COMMAND"
#
#   BUNDLE.tar.gz  local tarball; it is extracted into a fresh directory
#                  jc2-scratch/jobs/<stem>-<jobid>/ which is the working
#                  directory of COMMAND (paths inside COMMAND are relative
#                  to it). stdout/stderr of COMMAND go to <workdir>/run.log
#                  and the Slurm log jc2-scratch/jobs/<jobid>.slurm.log.
#
# Prints one line on success:  JOBID=<slurm-job-id>
set -euo pipefail

[ $# -eq 6 ] || { echo "usage: $0 CLUSTER BUNDLE.tar.gz THREADS TIME MEM \"COMMAND\"" >&2; exit 1; }
CLUSTER=$1; BUNDLE=$2; THREADS=$3; TIME=$4; MEM=$5; COMMAND=$6
case "$CLUSTER" in acluster|scluster) ;; *) echo "error: CLUSTER must be acluster or scluster" >&2; exit 1 ;; esac
[ -f "$BUNDLE" ] || { echo "error: bundle not found: $BUNDLE" >&2; exit 1; }

SSH_OPTS=(-o BatchMode=yes -o ConnectTimeout=15)
BASENAME=$(basename "$BUNDLE"); STEM=${BASENAME%.tar.gz}
REMOTE_BASE='jc2-scratch'
echo "[submit_cas_job] cluster=$CLUSTER bundle=$BASENAME threads=$THREADS time=$TIME mem=$MEM cmd='$COMMAND'" >&2
timeout 30 ssh "${SSH_OPTS[@]}" "$CLUSTER" "mkdir -p $REMOTE_BASE/inputs $REMOTE_BASE/jobs" \
  || { echo "error: remote mkdir failed" >&2; exit 1; }
timeout 300 scp "${SSH_OPTS[@]}" "$BUNDLE" "$CLUSTER:$REMOTE_BASE/inputs/$BASENAME" \
  || { echo "error: scp of $BUNDLE failed" >&2; exit 1; }

SBATCH_SCRIPT=$(mktemp); trap 'rm -f "$SBATCH_SCRIPT"' EXIT
cat > "$SBATCH_SCRIPT" <<EOS
#!/bin/bash
#SBATCH --job-name=jc2-$STEM
#SBATCH --time=$TIME
#SBATCH --mem=$MEM
#SBATCH --cpus-per-task=$THREADS
#SBATCH -o jc2-scratch/jobs/%j.slurm.log
set -x
export PATH="\$HOME/.local/bin:\$PATH"
eval "\$(\$HOME/.local/bin/micromamba shell hook --shell bash)"
micromamba activate cas
export OMP_NUM_THREADS=$THREADS
WORK="\$HOME/$REMOTE_BASE/jobs/$STEM-\${SLURM_JOB_ID}"
mkdir -p "\$WORK" && cd "\$WORK"
tar xzf "\$HOME/$REMOTE_BASE/inputs/$BASENAME"
echo "=== jc2 cas job start: \$(date -Is) host=\$(hostname) job=\${SLURM_JOB_ID} workdir=\$WORK ==="
echo "bundle sha256: \$(sha256sum "\$HOME/$REMOTE_BASE/inputs/$BASENAME" | cut -d' ' -f1)"
echo "cmd: $COMMAND"
/usr/bin/time -v bash -c '$COMMAND' > run.log 2>&1
rc=\$?
echo "=== jc2 cas job end: \$(date -Is) exit=\$rc ==="
tail -n 40 run.log
exit \$rc
EOS
REMOTE_SBATCH="$REMOTE_BASE/jobs/submit-${STEM}-$$.sbatch"
timeout 60 scp "${SSH_OPTS[@]}" "$SBATCH_SCRIPT" "$CLUSTER:$REMOTE_SBATCH" \
  || { echo "error: scp of sbatch script failed" >&2; exit 1; }
JOBID=$(timeout 30 ssh "${SSH_OPTS[@]}" "$CLUSTER" "sbatch --parsable \"\$HOME/$REMOTE_SBATCH\"") \
  || { echo "error: sbatch submission failed" >&2; exit 1; }
echo "cluster=$CLUSTER bundle=$BASENAME jobid=$JOBID workdir=\$HOME/$REMOTE_BASE/jobs/$STEM-$JOBID" >&2
echo "JOBID=$JOBID"
