#!/bin/bash
# Reviewer's replay (own ZvK code mybm.py, own exact word oracle wordcheck.py). Each step capped at 120 s.
cd "$(dirname "$0")"
F2='F:=FreeGroup(2);; a:=F.1;; b:=F.2;;'
g() { timeout 120 gap -q --quitonbreak -c "$1" "$2" 2>&1 | grep -v '^#I'; }
echo "== convention tests (known groups)"
timeout 120 python3 mybm.py cusp 1/3 "t^2,t^3" 2>/dev/null; g "NAME:=\"cusp\"; $F2 H:=F/[a*b*a/(b*a*b)];; N:=6;" cmp.g
timeout 120 python3 mybm.py t25 2/5 "t^2,t^5" 2>/dev/null; g "NAME:=\"t25\"; $F2 H:=F/[a*b*a*b*a/(b*a*b*a*b)];; N:=6;" cmp.g
timeout 120 python3 mybm.py tac 1/3 "t,t^2;t,0*t" 2>/dev/null; g "NAME:=\"tac\"; $F2 H:=F/[a*b*a*b/(b*a*b*a)];; N:=6;" cmp.g
timeout 120 python3 mybm.py pard 2/7 "t,t^2;t,2*t^2+1" 2>/dev/null; g "NAME:=\"pard\"; $F2 H:=F/[Comm(a,b)];; N:=5;" cmp.g
echo "== cone pairs M(2,3), M(2,5) in projections X = y + x/3, y + 2x/7, y + x/5"
timeout 120 python3 mybm.py m23 1/3 "t^2,t^3;2*t^2+1,t^3" 2>/dev/null; g 'NAME:="m23"; P:=3; N:=6;' prod.g
timeout 120 python3 mybm.py m25 2/7 "t^2,t^5;2*t^2+1,t^5" 2>/dev/null; g 'NAME:="m25"; P:=5; N:=5;' prod.g
timeout 120 python3 mybm.py m25_c1o5 1/5 "t^2,t^5;2*t^2+1,t^5" 2>/dev/null; g 'NAME:="m25_c1o5"; P:=5; N:=5;' prod.g
g 'NAME:="m25_c1o5";' letters.g; timeout 120 python3 wordcheck.py L_m25_c1o5.txt 2 3 1 4
echo "== author's simplified M(2,5) presentation, checked with the reviewer's word oracle"
cp ../G_m25.g R_auth_m25.g; g 'NAME:="auth_m25";' letters.g; timeout 120 python3 wordcheck.py L_auth_m25.txt 1 4 2 3
echo "== new Claim-R test: (t^2,t^5-t^3) [A2 cusp + node] u nodal (2,5) of author (kappa 1, 1/32)"
timeout 120 python3 census.py "t^2,t^5-t^3;2*t^2-1,t^5-3*t^3+t^2+2*t+3"
timeout 120 python3 mybm.py cn 2/7 "t^2,t^5-t^3" 2>/dev/null; timeout 120 python3 mybm.py nn 2/7 "2*t^2-1,t^5-3*t^3+t^2+2*t+3" 2>/dev/null
timeout 120 python3 mybm.py cnnn 2/7 "t^2,t^5-t^3;2*t^2-1,t^5-3*t^3+t^2+2*t+3" 2>/dev/null
g 'NAME:="cnnn"; C1:="cn"; C2:="nn"; N:=6;' union.g
