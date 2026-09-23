#!/bin/bash
# Generic rhoenum array worker. usage: sbatch --array=0-N%200 run_task.sh JOBTABLE STRIDE
# JOBTABLE lines: NAME PRESDIR MU NT TASK SPLIT FLAGS [PF]  (FLAGS comma-separated, e.g. -c,-k,-n,-s;
# PF = r6 selects item4/postfilter_r6.g (PF6), default engine/postfilter.g (PF))
# Array element i runs lines i*STRIDE .. i*STRIDE+STRIDE-1 (0-based). Each line writes
# out/NAME_FLAGTAG/muMU/tTASK.out (FLAGTAG = flags without - and ,) (rhoenum, checkpointed "C i" lines), then tTASK.pf (GAP postfilter),
# then gzips the .out. Resume = resubmit the same array: finished lines are skipped, partial
# ones are truncated after their last checkpoint and continued with rhoenum -r.
#SBATCH -J rho
#SBATCH -p compute
#SBATCH -c 1
#SBATCH --mem=3G
#SBATCH -o /home/ert/jc2-hpc-mono/logs/rho.%A_%a.out
set -u
ROOT=/home/ert/jc2-hpc-mono; ENV=/home/ert/opt/mamba/envs/jc2cas/bin
TAB=$1; STRIDE=${2:-1}; ID=${SLURM_ARRAY_TASK_ID:-0}
BIN=$ROOT/engine/rhoenum.$(hostname -s | sed 's/[0-9]*$//')
[ -x "$BIN" ] || BIN=$ROOT/engine/rhoenum
cd "$(dirname "$TAB")"
for k in $(seq $((ID*STRIDE+1)) $((ID*STRIDE+STRIDE))); do
  line=$(sed -n "${k}p" "$TAB"); [ -z "$line" ] && continue
  read NAME PRESDIR MU NT TASK SPLIT FLAGS PFK <<< "$line"
  PFG=$ROOT/engine/postfilter.g; PFN=PF; [ "${PFK:-}" = r6 ] && { PFG=$ROOT/item4/postfilter_r6.g; PFN=PF6; }
  TAG=${FLAGS//[-,]/}; D=out/${NAME}_$TAG/mu$MU; mkdir -p $D; O=$D/t$TASK.out; P=$D/t$TASK.pf
  [ -s "$P" ] && grep -q '^COUNTS' "$P" && continue
  if [ -s "$O" ] && ! grep -q '^DONE' "$O"; then
    awk '{buf[NR]=$0} /^C /{last=NR} END{for(i=1;i<=last;i++) print buf[i]}' "$O" > "$O.tmp" && mv "$O.tmp" "$O"
  fi
  if [ -s "$O.gz" ]; then gunzip -f "$O.gz"; fi
  if ! grep -q '^DONE' "$O" 2>/dev/null; then
    $BIN $PRESDIR/$NAME.pres $MU $NT $TASK $SPLIT ${FLAGS//,/ } -r -o "$O" || { echo "rhoenum failed $line"; continue; }
  fi
  grep -q '^DONE' "$O" || continue
  for try in 1 2 3; do
  $ENV/gap -q -b -A -o 2g <<GAPEOF > /dev/null 2>&1
Read("$PFG");
$PFN("$PRESDIR/$NAME.g", "$O", "$P.tmp", $MU);
QUIT;
GAPEOF
  grep -q '^COUNTS' "$P.tmp" 2>/dev/null && break; sleep 5; done
  if grep -q '^COUNTS' "$P.tmp" 2>/dev/null; then mv "$P.tmp" "$P"; gzip -f "$O";
    grep -q '^SEED' "$P" && echo "!!!!! SEED FOUND in $P !!!!!"; fi
done
exit 0
