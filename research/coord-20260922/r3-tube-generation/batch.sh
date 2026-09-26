#!/bin/bash
# batch of path-choice cross-checks; every single words.py / gap call is under its own 100 s timeout
export SCRATCH=${SCRATCH:-/tmp}
cd "$(dirname "$0")"
RHO=0.2 ./runall.sh L5 0 far L1.375 > l5_variants.log 2>&1
RHO=0.05 DELTA=1e-6 ./runall.sh B4 0 direct far > b4_rho005.log 2>&1
RHO=0.05 DELTA=1e-6 ./runall.sh L5 0 direct far > l5_rho005.log 2>&1
echo done > batch.done
