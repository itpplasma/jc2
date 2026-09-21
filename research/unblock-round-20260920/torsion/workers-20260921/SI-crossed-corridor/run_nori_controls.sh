#!/bin/bash
# Nori-number controls (nori_infinity.sage).  Worker SI-crossed-corridor, 21 Sep 2026.
cd "$(dirname "$0")"
run() { echo "=== $1 : p=$2 , q=$3"; timeout 300 sage nori_infinity.sage "$2" "$3" 2>&1 | grep -E 'infinity multiplicity|delta_fin|^nodes|unibranch|WARNING|profile|NORI|applies'; }
run "m1 nodal (2,3) one node [expect C~^2=6, N=4>0, pi1=Z]" "t^2+t" "t^3"
run "m1 cuspidal cubic (2,3) [nonabelian B_3; expect N<=0]" "t^2" "t^3"
run "m1 monomial (3,4) [nonabelian <a,b|a^3=b^4>; expect N<=0]" "t^3" "t^4"
run "m1 (3,4) c=2 two cusps + node [torsion/06: nonabelian; expect N<=0]" "t^3-3*t" "t^4-2*t^2"
run "m1 (3,4) c=1 one cusp + 2 nodes [torsion/06 threshold: N=2>0]" "t^3-3*t" "t^4-4*t"
run "W2 lam=3 member (2,2,5)" "t^4+4*t" "t^10 + 10*t^7 + 3*t^6 + 30*t^4 + 18*t^3 - 2*t^2 + 20*t"
run "W2 lam=1 member (2,2,5)" "t^4+4*t" "t^10 + 10*t^7 + 1*t^6 + 30*t^4 + 6*t^3 - 14*t^2 + 20*t"
run "W2 lam=10/3 member (nu_1=0, leaves class)" "t^4+4*t" "t^10 + 10*t^7 + 10/3*t^6 + 30*t^4 + 20*t^3 + 0*t^2 + 20*t"
run "W2 s=7 member (2,2,7)" "t^4+4*t" "t^14 + 14*t^11 + 70*t^8 - 140*t^6/3 + 140*t^5 - 280*t^3 - 140*t^2"
run "W2 s=9 member (2,2,9)" "t^4+4*t" "t^18 + 18*t^15 + 126*t^12 - 19656*t^10/233 + 420*t^9 - 196560*t^7/233 + 21000*t^6/233 - 589680*t^4/233 - 696024*t^3/233 - 420336*t^2/233 - 393120*t/233"
run "generic (4,10) m'=2 random-ish [separation at x^(9/4)]" "t^4+4*t" "t^10+t^9+t^3+2*t"
