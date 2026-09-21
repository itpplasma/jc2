#!/bin/bash
# run_batch.sh -- straight-arm braid monodromy (sage/sirocco), fold-inclusive chain test (Stallings), GAP tests
# for the fold curves in curves.txt: NAME|p|q|x0re|x0im ... ; logs go to $SCR, word files to $D.
D=/home/ert/proj/jc2/research/unblock-round-20260920/torsion/workers-20260921/R1-fold-inclusive
SCR=/mnt/storage/claude-scratch/jc2/R1-fold-inclusive; mkdir -p $SCR/gap; cd $SCR
LIST=${1:-$D/curves.txt}
while IFS='|' read -r NAME P Q X0R X0I; do
  [ -z "$NAME" ] && continue; case "$NAME" in \#*) continue;; esac
  TAG="${NAME}_straight_${X0R}_${X0I}"; TAG="${TAG//\//d}"; TAG="${TAG//-/m}"
  echo "=== $NAME x0=($X0R,$X0I)  $(date +%T)"
  if [ ! -f "$D/${TAG}_words.py" ]; then
    FOLD_OUT=$D timeout 600 sage $D/fold_straight.sage "$NAME" "$P" "$Q" "$X0R" "$X0I" 2>&1 | grep -v "^$" | tail -5
  fi
  [ -f "$D/${TAG}_words.py" ] || { echo "   NO WORDS FILE (sage failed/timeout)"; continue; }
  timeout 300 python3 $D/fold_chain.py "$D/${TAG}_words.py" all $SCR/gap 2>&1 | grep -v "wrote"
  for J in 1 2; do
    F="$SCR/gap/${TAG}_j${J}.g"; [ -f "$F" ] || continue
    timeout 600 gap -q -b -c "DATAFILE := \"$F\";; Read(\"$D/fold_gap_test.g\"); QUIT;" 2>&1 | grep -v "packagemanager\|RootPaths"
  done
done < "$LIST"
echo "=== batch done $(date +%T)"
