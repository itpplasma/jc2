#!/usr/bin/env bash
# run_capped.sh -- memory- and time-bounded Singular runner.
#
# An UNCAPPED first attempt at the standard-grading slimgb computation for
# all six ideals (see report.md, "Resource safety") caused one process
# (sector_1_2_4_6_orig_std) to grow to roughly 40 GB resident memory within
# about 3 minutes on this shared machine, dropping system-wide available
# memory to under 1 GB while another, unrelated agent process was also
# running. All six were killed as a safety measure before any completed.
# Every subsequent Singular invocation in this directory therefore goes
# through this wrapper, which imposes a hard virtual-memory ceiling via
# `ulimit -v` (so Singular fails with its own clean "no more memory" error,
# or the OS kills it, well before it can again threaten the host) in
# addition to the usual wall-clock `timeout`.
#
# Usage: run_capped.sh <memKB> <timeoutSec> <singfile> <logfile>
memKB=$1; tsec=$2; sf=$3; lf=$4
(
  ulimit -v "$memKB"
  /usr/bin/time -v timeout "$tsec" Singular -q "$sf"
) > "$lf" 2>&1
echo "EXIT:$?" >> "$lf"
