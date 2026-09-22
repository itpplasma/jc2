#!/bin/bash
# Reviewer's replay (each step capped at 120 s). Own code only: census_param.py (sympy), mytrack.py (numpy tracker + own ZvK),
# calib.g / prodcheck.g / prodcheck_mut.g (GAP; SL2(Z) x exponent-sum oracle). No sirocco, no author script is called.
cd "$(dirname "$0")"
timeout 120 python3 census_param.py u3 u3b
for k in cusp tac lines3 twopar para2 a4 twocls; do timeout 120 python3 mytrack.py $k 2/9 R_$k.g; done
timeout 120 gap -q calib.g 2>&1 | grep -v '^#I'
timeout 120 python3 mytrack.py u3 2/9 R_u3_a.g; timeout 120 python3 mytrack.py u3 -3/11 R_u3_b.g
for K in u3_a u3_b; do timeout 120 gap -q -c "KIND:=\"$K\";" prodcheck.g 2>&1 | grep -v '^#I'; done
timeout 120 gap -q -c 'KIND:="u3_a";' prodcheck_mut.g 2>&1 | grep -E "mutant|sanity"
echo 'Read("R_twocls.g"); S := Range(IsomorphismSimplifiedFpGroup(G)); Print("twocls ", comp, " ", RelatorsOfFpGroup(S), "\n"); QUIT;' | timeout 60 gap -q 2>&1 | grep -v '^#I'
