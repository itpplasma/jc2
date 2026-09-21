#!/bin/bash
cd "$(dirname "$0")"
while read -r r s mus Ks; do eval timeout 900 sage vertical_config_enumerator.sage $r $s "$mus" "$Ks" 2>&1 | grep "exported"; done < undecided47.txt
ls G_rigid_4_7_*_full.g 2>/dev/null | sed -E 's/G_(.*)_full\.g/"\1"/' | paste -sd, > names47.txt
gap -q -c "names := [ $(cat names47.txt) ];;" kb_decide.g > kb_decide_47.log 2>&1
