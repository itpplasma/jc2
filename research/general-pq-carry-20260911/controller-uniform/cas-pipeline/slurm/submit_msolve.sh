#!/usr/bin/env bash
# Submit a modular msolve run to a Slurm cluster (acluster or scluster).
#
# Usage:
#   submit_msolve.sh CLUSTER INPUT.ms THREADS [TIME] [MEM] [EXTRA_MSOLVE_FLAGS]
#
#   CLUSTER    ssh alias: acluster | scluster (ProxyJump faepmac1 already
#              configured in ~/.ssh/config; must be reachable non-interactively)
#   INPUT.ms   local path to an msolve input file (first line: variable list,
#              second line: characteristic, remaining lines: polynomials)
#   THREADS    -t value passed to msolve, also requested as --cpus-per-task
#   TIME       sbatch --time (default: 12:00:00)
#   MEM        sbatch --mem  (default: 200G)
#   EXTRA_MSOLVE_FLAGS  extra flags appended verbatim to the msolve command
#              line, e.g. "-g 2" to also print the reduced Groebner basis.
#              Quote as one argument.
#   SCP_TIMEOUT (environment, seconds, default 120): the scp deadline for the
#              input; raise it for inputs above ~250 MB (measured ~2.3 MB/s
#              through the ProxyJump; the T9 H10 corner inputs are 0.3-1 GB).
#   MSOLVE_BIN (environment, default "msolve"): the msolve executable the job
#              runs, resolved on the cluster inside the "cas" env (on PATH or
#              an absolute path). "msolve-int64" is the 64-bit-term-index
#              build of ../msolve-fork.md for inputs with terms x nvars > 2^31.
#
# Every job runs in the pre-built micromamba env "cas" (see cluster-howto.md)
# and is named "jc2-<input stem>" per the job-name-prefix convention.
#
# Prints one line on success:  JOBID=<slurm-job-id>
set -euo pipefail

usage() {
  echo "usage: $0 CLUSTER INPUT.ms THREADS [TIME=12:00:00] [MEM=200G] [EXTRA_MSOLVE_FLAGS]" >&2
  exit 1
}

[ $# -ge 3 ] || usage

CLUSTER=$1
INPUT=$2
THREADS=$3
TIME=${4:-12:00:00}
MEM=${5:-200G}
EXTRA_FLAGS=${6:-}
SCP_TIMEOUT=${SCP_TIMEOUT:-120}
MSOLVE_BIN=${MSOLVE_BIN:-msolve}

case "$CLUSTER" in
  acluster|scluster) ;;
  *) echo "error: CLUSTER must be acluster or scluster, got '$CLUSTER'" >&2; exit 1 ;;
esac

[ -f "$INPUT" ] || { echo "error: input file not found: $INPUT" >&2; exit 1; }

SSH_OPTS=(-o BatchMode=yes -o ConnectTimeout=15)
SCP_OPTS=(-o BatchMode=yes -o ConnectTimeout=15)

BASENAME=$(basename "$INPUT")
STEM=${BASENAME%.ms}
# Relative to the remote login/home directory: ssh's default remote cwd and
# scp/sftp's default remote root are both $HOME, so a bare relative path
# works for both without needing shell expansion of $HOME on the scp side
# (scp does not run the destination through a shell, so "$HOME/..." would be
# taken as a literal directory named "$HOME").
REMOTE_BASE='jc2-scratch'

echo "[submit_msolve] cluster=$CLUSTER input=$BASENAME threads=$THREADS time=$TIME mem=$MEM bin=$MSOLVE_BIN extra='${EXTRA_FLAGS}'" >&2

timeout 30 ssh "${SSH_OPTS[@]}" "$CLUSTER" "mkdir -p $REMOTE_BASE/inputs $REMOTE_BASE/jobs" \
  || { echo "error: could not create remote directories on $CLUSTER (mkdir timed out or failed)" >&2; exit 1; }

timeout "$SCP_TIMEOUT" scp "${SCP_OPTS[@]}" "$INPUT" "$CLUSTER:$REMOTE_BASE/inputs/$BASENAME" \
  || { echo "error: scp of $INPUT to $CLUSTER failed or timed out" >&2; exit 1; }

SBATCH_SCRIPT=$(mktemp)
trap 'rm -f "$SBATCH_SCRIPT"' EXIT

cat > "$SBATCH_SCRIPT" <<EOF
#!/bin/bash
#SBATCH --job-name=jc2-$STEM
#SBATCH --time=$TIME
#SBATCH --mem=$MEM
#SBATCH --cpus-per-task=$THREADS
#SBATCH -o jc2-scratch/jobs/%j.slurm.log

set -x
# Do not rely on ~/.bashrc: on scluster it returns early for non-interactive
# shells (the "case \$- in *i*) ;; *) return;; esac" guard) and never reaches
# the PATH export, so micromamba would not be found. Use the fixed install
# location directly instead (~/.local/bin/micromamba on both clusters).
export PATH="\$HOME/.local/bin:\$PATH"
eval "\$(\$HOME/.local/bin/micromamba shell hook --shell bash)"
micromamba activate cas

IN="\$HOME/jc2-scratch/inputs/$BASENAME"
OUT="\$HOME/jc2-scratch/jobs/\${SLURM_JOB_ID}.out"

echo "=== jc2 msolve start: \$(date -Is) host=\$(hostname) job=\${SLURM_JOB_ID} ==="
echo "input : \$IN"
echo "sha256: \$(sha256sum "\$IN" | cut -d' ' -f1)"
echo "binary: $MSOLVE_BIN = \$(command -v $MSOLVE_BIN) sha256 \$(sha256sum "\$(command -v $MSOLVE_BIN)" | cut -d' ' -f1)"
echo "banner: \$($MSOLVE_BIN -h 2>&1 | grep -m1 version)"
echo "cmd   : $MSOLVE_BIN -t $THREADS -v 2 -f \$IN -o \$OUT $EXTRA_FLAGS"

/usr/bin/time -v $MSOLVE_BIN -t $THREADS -v 2 -f "\$IN" -o "\$OUT" $EXTRA_FLAGS
rc=\$?
echo "=== jc2 msolve end: \$(date -Is) exit=\$rc ==="
exit \$rc
EOF

REMOTE_SBATCH="jc2-scratch/jobs/submit-${STEM}-$$.sbatch"
timeout 60 scp "${SCP_OPTS[@]}" "$SBATCH_SCRIPT" "$CLUSTER:$REMOTE_SBATCH" \
  || { echo "error: scp of sbatch script to $CLUSTER failed or timed out" >&2; exit 1; }

JOBID=$(timeout 30 ssh "${SSH_OPTS[@]}" "$CLUSTER" "sbatch --parsable \"\$HOME/$REMOTE_SBATCH\"") \
  || { echo "error: sbatch submission on $CLUSTER failed or timed out" >&2; exit 1; }

echo "cluster=$CLUSTER input=$BASENAME jobid=$JOBID remote_out=\$HOME/jc2-scratch/jobs/${JOBID}.out remote_log=\$HOME/jc2-scratch/jobs/${JOBID}.slurm.log" >&2
echo "JOBID=$JOBID"
