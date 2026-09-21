#!/bin/bash
# queue of maximal-cusp cells not covered by note 06 or Nori (note 25 section 4); logs run_mc_*.log
cd "$(dirname "$0")"
run() { sage maxcusp_curve.sage "$1" "$2" "$3" > "run_mc_$1.log" 2>&1; }
run mc47_bcube  "(xi+1)*xi*(xi-2)"              "xi^3"                          # (4,7), degenerate b' = 3 xi^2 pattern
run mc49_gen    "(xi+1)*xi*(xi-2)"              "xi^5 + 2*xi^4 - xi^2 + 3*xi - 1"   # (4,9), d=5, open (Nori needs d>=6)
run mc59_gen    "(xi+2)*(xi+1)*(xi-1)*(xi-3)"   "xi^4 - 2*xi^3 + xi + 2"        # (5,9), d=4, open
run mc79_gen    "(xi+3)*(xi+2)*(xi+1)*(xi-1)*(xi-2)*(xi-4)" "xi^2 + xi - 1"     # (7,9), d=2, unique X_(7,2), open
run mc5_11_gen  "(xi+2)*(xi+1)*(xi-1)*(xi-3)"   "xi^6 + xi^5 - 3*xi^3 + 2*xi - 1"   # (5,11), d=6, open
run mc6_11_gen  "(xi+2)*(xi+1)*xi*(xi-1)*(xi-3)" "xi^5 - xi^4 + 2*xi^2 - xi + 1"   # (6,11), d=5, open
