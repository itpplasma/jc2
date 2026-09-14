#!/usr/bin/env bash
# Fetch the msolve result and Slurm log of a job submitted by submit_msolve.sh.
#
# Usage: fetch.sh CLUSTER JOBID
#
# Copies:
#   $HOME/jc2-scratch/jobs/<JOBID>.out        (msolve result file)
#   $HOME/jc2-scratch/jobs/<JOBID>.slurm.log  (Slurm stdout/stderr log)
# from CLUSTER into:
#   ~/data/jc2-scratch/cluster/<JOBID>/
# and prints sacct state/elapsed/maxrss for the job.
set -euo pipefail

usage() { echo "usage: $0 CLUSTER JOBID" >&2; exit 1; }
[ $# -eq 2 ] || usage

CLUSTER=$1
JOBID=$2

case "$CLUSTER" in
  acluster|scluster) ;;
  *) echo "error: CLUSTER must be acluster or scluster, got '$CLUSTER'" >&2; exit 1 ;;
esac

SSH_OPTS=(-o BatchMode=yes -o ConnectTimeout=15)
SCP_OPTS=(-o BatchMode=yes -o ConnectTimeout=15)

LOCAL_DIR="$HOME/data/jc2-scratch/cluster/$JOBID"
mkdir -p "$LOCAL_DIR"

echo "[fetch] sacct for job $JOBID on $CLUSTER:" >&2
timeout 30 ssh "${SSH_OPTS[@]}" "$CLUSTER" \
  "sacct -j $JOBID --format=JobID,JobName%20,State,Elapsed,MaxRSS,ExitCode -P" \
  || echo "warning: sacct query timed out or failed (job may not be registered yet)" >&2

# Relative to the remote home directory: scp/sftp does not run the
# destination/source through a shell, so a literal "$HOME/..." would be
# read as a directory named "$HOME" rather than being expanded.
REMOTE_OUT="jc2-scratch/jobs/${JOBID}.out"
REMOTE_LOG="jc2-scratch/jobs/${JOBID}.slurm.log"

got_out=0
got_log=0

if timeout 120 scp "${SCP_OPTS[@]}" "$CLUSTER:$REMOTE_OUT" "$LOCAL_DIR/${JOBID}.out" 2>/dev/null; then
  got_out=1
else
  echo "warning: could not fetch $REMOTE_OUT from $CLUSTER (job may still be running)" >&2
fi

if timeout 120 scp "${SCP_OPTS[@]}" "$CLUSTER:$REMOTE_LOG" "$LOCAL_DIR/${JOBID}.slurm.log" 2>/dev/null; then
  got_log=1
else
  echo "warning: could not fetch $REMOTE_LOG from $CLUSTER" >&2
fi

echo "[fetch] local copies under $LOCAL_DIR (out=$got_out log=$got_log)" >&2

if [ "$got_out" -eq 1 ]; then
  echo "[fetch] result:" >&2
  head -c 500 "$LOCAL_DIR/${JOBID}.out" >&2
  echo >&2
fi
