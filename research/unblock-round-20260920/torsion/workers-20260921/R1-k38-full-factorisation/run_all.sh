#!/bin/bash
# run_all.sh -- replay of the whole R1-k38-full-factorisation pipeline (about 5 minutes).  Run from this directory.
# Outputs: data/*_bm.json (sirocco braids), data/*_data.g (full ZvK presentation + cocycles + pieces, c295_data.g format),
# data/*_pieces_data.g (Puiseux-form presentation), data/*_cert.json (normal-closure certificates), logs/*.log.
set -u
HERE=$(cd "$(dirname "$0")" && pwd); cd "$HERE/data" || exit 1
NOFOLD=$HERE/../R1-nofold; NFS=$HERE/../R1-no-fixed-sheet
run() { local log=$1; shift; { date -Is; echo "CMD: $*"; "$@"; echo "EXIT $?"; } 2>&1 | grep -v 'packagemanager package is not available\|RootPaths' > "$HERE/logs/$log"; }
run bm_K38n.log timeout 600 sage $HERE/bm_sirocco.sage K38n '4*t^3-3*t' '16*t^8-32*t^7+8*t^5+14*t^4-8*t^2+t' .
run bm_c295.log timeout 600 sage $HERE/bm_sirocco.sage c295 '-5*t^4-2*t' '4*t^5+t^2' .
run bm_R295.log timeout 600 sage $HERE/bm_sirocco.sage R295 '4*t^5-5*t^4+t^2-2*t' '-5*t^4-2*t' .
run bm_K38y.log timeout 600 sage $HERE/bm_sirocco.sage K38y '16*t^8-32*t^7+8*t^5+14*t^4-8*t^2+t' '4*t^3-3*t' .
run make_K38n.log timeout 600 python3 $HERE/make_data.py K38n_bm.json K38n $NFS/K38n_data.g
run make_c295.log timeout 600 python3 $HERE/make_data.py c295_bm.json c295 $NOFOLD/c295_data.g
run make_R295.log timeout 600 python3 $HERE/make_data.py R295_bm.json R295
run make_K38y.log timeout 600 python3 $HERE/make_data.py K38y_bm.json K38y
run fold_controls.log timeout 600 python3 $HERE/fold_controls.py
run gap_k38_direct.log timeout 600 gap -q -b $HERE/run_k38_direct.g
run gap_k38_core.log timeout 900 gap -q -b $HERE/run_k38_core.g
run gap_c295_core.log timeout 900 gap -q -b $HERE/run_c295_core.g
run gap_profiles.log timeout 900 gap -q -b $HERE/run_profiles.g
run gap_R295.log timeout 600 gap -q -b $HERE/run_R295.g
run gap_k38_mut.log timeout 600 gap -q -b $HERE/run_k38_mut.g
rm -rf $HERE/__pycache__
echo done
