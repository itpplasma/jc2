#!/bin/bash
# compute the actual groups of all rigid vertical candidates listed in vertical_config_enumerator_r4s7.log (types (3,4),(3,5),(4,5),(3,7),(4,7))
cd "$(dirname "$0")"
grep RIGID vertical_config_enumerator_r4s7.log | while read -r line; do
  rs=$(echo "$line" | sed -E 's/^\(([0-9]+),([0-9]+)\).*/\1 \2/'); mus=$(echo "$line" | sed -E 's/.*crit-mults=(\[[^]]*\]).*/\1/'); Ks=$(echo "$line" | sed -E 's/.*conditions K=(\([^)]*\)).*/\1/')
  echo "=== $line"
  timeout 600 sage vertical_config_enumerator.sage $rs "$mus" "$Ks" 2>&1 | grep -v "^#" | cut -c1-220
done
