#!/bin/bash
cd "$(dirname "$0")"
while read -r r s mus Ks; do echo "=== ($r,$s) $mus $Ks"; eval timeout 1500 sage vertical_config_enumerator.sage $r $s "$mus" "$Ks" 2>&1 | grep -v "^#" | cut -c1-200; done < nocert_r4s7.txt
