#!/bin/bash
cd "$(dirname "$0")"
while read -r r s mus Ks; do eval timeout 900 sage vertical_config_enumerator.sage $r $s "$mus" "$Ks" 2>&1 | grep "exported"; done < undecided47b.txt
names=$(sed -E 's/^4 7 "\[(.*)\]" "\((.*)\)"$/\1 \2/' undecided47b.txt | tr -d ', ' | awk '{print "\"rigid_4_7_" substr($0,1,3) "_" substr($0,4) "\""}' | paste -sd,)
gap -q -c "names := [ $names ];;" kb_decide.g > kb_decide_47b.log 2>&1
