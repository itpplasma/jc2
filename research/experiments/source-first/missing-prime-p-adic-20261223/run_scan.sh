#!/bin/sh
# prime scan of the top-local test, 6 cases in parallel, 300 s per case
run1() { timeout 300 sage toplocal1.sage $1 $2 $3 $4 "$5" "$6" $7 $8 $9 24 2 120 2>&1 | grep -v '^$' | tail -1 | grep . || echo "$1 e=$2 p=$9: overall timeout 300 s"; }
export -f run1 2>/dev/null
cat cases_scan.txt | while read l; do echo "$l"; done | xargs -P 6 -L 1 sh -c 'timeout 300 sage toplocal1.sage $0 $1 $2 $3 "$4" "$5" $6 $7 $8 24 2 120 2>&1 | grep -v "^$" | tail -1'
