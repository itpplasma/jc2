#!/bin/bash
# usage: check.sh NAME PROJ  -> runs bm.py, then GAP invariants on the resulting presentation
set -o pipefail
out=pres_${1}_${2}.g
timeout 110 python3 bm.py $1 $2 > $out || { echo "$1 $2 bm FAILED"; exit 1; }
cat > chk_tmp_$1_$2.g <<EOG
Read("$out");
H:=SimplifiedFpGroup(G);;
li:=LowIndexSubgroupsFpGroup(G,6);;
Print("$1 $2 ab=",AbelianInvariants(G)," simpgens=",Length(GeneratorsOfGroup(H)),
 " lowidx6=",SortedList(List(li,K->Index(G,K))),"\n");
QUIT;
EOG
timeout 110 gap -q chk_tmp_$1_$2.g < /dev/null 2>&1 | grep -v '^#I'
rm -f chk_tmp_$1_$2.g
