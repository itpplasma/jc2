#!/bin/bash
# Reproduces decide.log, control.log and maple_check.log (each run capped at 115 s on the workstation).
cd "$(dirname "$0")"
D=${TMPDIR:-/tmp}/family-140-56-mpl; mkdir -p "$D"
run() { out=$(timeout 115 sage decide.sage "$@" 2>&1 | grep -v '^0$'); rc=$?; echo "$out"; if ! echo "$out" | grep -q 'Groebner basis'; then echo "   -> not finished within 115 s"; fi; }
{
for c in "2 f1=0" "2 f1=1" "3 f1=0" "4 f1=0" "6 f1=0"; do run $c; done
run 3 f1=1
run 5 f1=0
run 5 f1=0 x libsingular:std
run 7 f1=0
} > decide.log
for c in "2 f1=0" "2 f1=1"; do timeout 115 sage control.sage $c 2>&1 | grep -v '^0$'; done > control.log
{ for c in "2 f1=0" "2 f1=1" "3 f1=0"; do set -- $c; timeout 115 sage decide.sage $1 $2 "$D/sys_m$1_${2/=/}.mpl" >/dev/null 2>&1; timeout 115 maple -q "$D/sys_m$1_${2/=/}.mpl" 2>&1 | tail -1; done; } > maple_check.log
